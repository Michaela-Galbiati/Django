from collections import Counter
from math import ceil

from django.conf import settings
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.db.models.functions import ExtractMonth, ExtractYear
from django.http import Http404
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views.decorators.http import require_safe

from .demo import POSTS
from .models import Post

PAGE_SIZE = 6
MONTHS = ("janeiro", "fevereiro", "março", "abril", "maio", "junho",
          "julho", "agosto", "setembro", "outubro", "novembro", "dezembro")


def published():
    if settings.DEMO_MODE:
        return sorted(POSTS, key=lambda p: (p["created_at"], p["pk"]), reverse=True)
    return Post.objects.filter(published=True).select_related("author")


def category_counts():
    if settings.DEMO_MODE:
        counts = Counter(p["category"] for p in POSTS if p["category"])
        return [{"category": category, "total": total} for category, total in sorted(counts.items())]
    return list(published().exclude(category="").values("category")
                .annotate(total=Count("pk")).order_by("category"))


def filtered(posts, query="", category="", year=None, month=None):
    if settings.DEMO_MODE:
        return [p for p in posts
                if (not category or p["category"] == category)
                and (not year or p["created_at"].year == year)
                and (not month or p["created_at"].month == month)
                and (not query or query.casefold() in p["title"].casefold()
                     or query.casefold() in p["resumo"].casefold())]
    if category:
        posts = posts.filter(category=category)
    if year:
        posts = posts.filter(created_at__year=year)
    if month:
        posts = posts.filter(created_at__month=month)
    if query:
        posts = posts.filter(Q(title__icontains=query) | Q(resumo__icontains=query))
    return posts


def has_posts(posts):
    return bool(posts) if settings.DEMO_MODE else posts.exists()


def listing(request, *, title, subtitle, active, category=None, year=None, month=None, clear_url):
    query = request.GET.get("q", "").strip()[:100]
    selected = (request.GET.get("categoria", "").strip()[:60] if category is None else category)
    posts = filtered(published(), query, selected, year, month)
    page = Paginator(posts, PAGE_SIZE).get_page(request.GET.get("page"))
    return render(request, "home.html", {
        "posts": page.object_list, "page": page, "categories": category_counts(),
        "query": query, "category": selected, "fixed_category": category is not None,
        "demo": settings.DEMO_MODE, "title": title, "subtitle": subtitle,
        "active": active, "clear_url": clear_url,
    })


@require_safe
def home(request):
    return listing(request, title="Ideias em evolução.", subtitle="Leituras curtas sobre engenharia, qualidade e produto. Uma experiência editorial construída com Django.", active="home", clear_url=reverse("home"))


@require_safe
def articles(request):
    return listing(request, title="Todos os artigos", subtitle="Explore o acervo por tema, título ou resumo.", active="articles", clear_url=reverse("articles"))


@require_safe
def categories(request):
    return render(request, "categories.html", {
        "categories": category_counts(), "demo": settings.DEMO_MODE, "active": "categories",
    })


@require_safe
def category_detail(request, category):
    if not category or not has_posts(filtered(published(), category=category)):
        raise Http404
    return listing(request, title=category, subtitle="Artigos publicados nesta categoria.", active="categories", category=category, clear_url=reverse("category_detail", args=[category]))


@require_safe
def archive(request):
    if settings.DEMO_MODE:
        counts = Counter((p["created_at"].year, p["created_at"].month) for p in POSTS)
        rows = [{"year": y, "month": m, "total": n} for (y, m), n in sorted(counts.items(), reverse=True)]
    else:
        rows = published().annotate(year=ExtractYear("created_at"), month=ExtractMonth("created_at")).values("year", "month").annotate(total=Count("pk")).order_by("-year", "-month")
    years = {}
    for row in rows:
        group = years.setdefault(row["year"], {"year": row["year"], "total": 0, "months": []})
        group["total"] += row["total"]
        group["months"].append({**row, "name": MONTHS[row["month"] - 1].capitalize()})
    return render(request, "archive.html", {"years": years.values(), "demo": settings.DEMO_MODE, "active": "archive"})


@require_safe
def archive_detail(request, year, month=None):
    if not 1 <= year <= 9999 or (month is not None and not 1 <= month <= 12):
        raise Http404
    if not has_posts(filtered(published(), year=year, month=month)):
        raise Http404
    title = f"{MONTHS[month - 1].capitalize()} de {year}" if month else str(year)
    return listing(request, title=title, subtitle="Publicações deste período.", active="archive",
                   year=year, month=month, clear_url=reverse("archive_month" if month else "archive_year", args=[year, month] if month else [year]))


@require_safe
def detail(request, pk):
    posts = published()
    if settings.DEMO_MODE:
        post = next((p for p in posts if p["pk"] == pk), None)
        if post is None:
            raise Http404
        related = [p for p in posts if p["category"] == post["category"] and p["pk"] != pk][:3]
        content = post["content"]
    else:
        post = get_object_or_404(posts, pk=pk)
        related = posts.filter(category=post.category).exclude(pk=pk)[:3]
        content = post.content
    return render(request, "detail.html", {
        "post": post, "related": related, "minutes": max(1, ceil(len(content.split()) / 200)),
        "demo": settings.DEMO_MODE, "active": "articles",
    })
