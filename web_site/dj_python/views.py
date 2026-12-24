from django.conf import settings
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_safe

from .demo import POSTS
from .models import Post


@require_safe
def home(request):
    query = request.GET.get("q", "").strip()[:100]
    category = request.GET.get("categoria", "").strip()[:60]
    if settings.DEMO_MODE:
        categories = sorted({post["category"] for post in POSTS})
        posts = [p for p in POSTS if (not category or p["category"] == category)
                 and (not query or query.casefold() in (p["title"] + " " + p["resumo"]).casefold())]
    else:
        base = Post.objects.filter(published=True)
        categories = sorted(set(base.values_list("category", flat=True)))
        posts = base.select_related("author")
        if category:
            posts = posts.filter(category=category)
        if query:
            posts = posts.filter(Q(title__icontains=query) | Q(resumo__icontains=query))
    return render(request, "home.html", {"posts": posts, "categories": categories,
                  "query": query, "category": category, "demo": settings.DEMO_MODE})


@require_safe
def detail(request, pk):
    if settings.DEMO_MODE:
        post = next((p for p in POSTS if p["pk"] == pk), None)
        if post is None:
            raise Http404
    else:
        post = get_object_or_404(Post.objects.select_related("author"), pk=pk, published=True)
    return render(request, "detail.html", {"post": post, "demo": settings.DEMO_MODE})
