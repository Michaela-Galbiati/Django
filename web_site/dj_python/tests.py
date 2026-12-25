from unittest import skipIf, skipUnless
from django.conf import settings
from django.contrib.auth import get_user_model
from django.test import SimpleTestCase, TestCase
from django.urls import reverse
from .models import Post


@skipIf(settings.DEMO_MODE, "Local ORM mode only")
class EditorialTests(TestCase):
    def setUp(self):
        self.author = get_user_model().objects.create_superuser("local-editor", password="test-only-password")
        self.post = Post.objects.create(title="Teste editorial", resumo="Resumo de exemplo", content="<script>alert(1)</script>", author=self.author, published=True, category="Qualidade")
        self.draft = Post.objects.create(title="Rascunho reservado", resumo="não publicado", content="teste", author=self.author)

    def test_lists_published_only(self):
        result = self.client.get("/")
        self.assertContains(result, self.post.title)
        self.assertNotContains(result, self.draft.title)
        self.assertEqual(self.client.get(reverse("detail", args=[self.draft.pk])).status_code, 404)

    def test_category_and_search(self):
        self.assertContains(self.client.get("/", {"q": "editorial", "categoria": "Qualidade"}), self.post.title)
        self.assertNotContains(self.client.get("/", {"q": "ausente"}), self.post.title)

    def test_html_in_content_is_escaped(self):
        result = self.client.get(reverse("detail", args=[self.post.pk]))
        self.assertContains(result, "&lt;script&gt;")
        self.assertNotContains(result, "<script>alert(1)</script>")

    def test_editor_admin_requires_login(self):
        response = self.client.get("/admin/dj_python/post/")
        self.assertEqual(response.status_code, 302)
        self.client.force_login(self.author)
        self.assertContains(self.client.get("/admin/dj_python/post/"), self.post.title)
        self.draft.published = True
        self.draft.save()
        self.assertContains(self.client.get("/"), self.draft.title)


@skipUnless(settings.DEMO_MODE, "Hosted mode only")
class HostedTests(SimpleTestCase):
    def test_demo_home_without_database(self):
        self.assertContains(self.client.get("/"), "Arquitetura que começa simples")
        self.assertContains(self.client.get("/"), "somente leitura")

    def test_filters_and_article_without_database(self):
        self.assertContains(self.client.get("/", {"categoria": "Qualidade"}), "Testes que explicam")
        self.assertNotContains(self.client.get("/", {"categoria": "Qualidade"}), "Arquitetura que começa")
        self.assertContains(self.client.get("/artigos/1/"), "Arquitetura que começa")
        self.assertEqual(self.client.get("/artigos/999/").status_code, 404)

    def test_admin_and_mutation_not_available(self):
        self.assertEqual(self.client.get("/admin/").status_code, 404)
        self.assertEqual(self.client.post("/").status_code, 405)
        self.assertEqual(self.client.post("/artigos/1/").status_code, 405)


@skipIf(settings.DEMO_MODE, "Local ORM mode only")
class ExpandedEditorialTests(TestCase):
    def setUp(self):
        from datetime import date
        self.author = get_user_model().objects.create_user("editor")
        self.posts = [Post.objects.create(title=f"Publicação {i}", resumo="Conteúdo exemplo",
                      content="Texto de exemplo", author=self.author, published=True,
                      category="Engenharia" if i < 7 else "Produto") for i in range(9)]
        Post.objects.filter(pk__in=[p.pk for p in self.posts]).update(created_at=date(2025, 12, 1))
        self.draft = Post.objects.create(title="Rascunho de engenharia", resumo="restrito",
                     content="teste", author=self.author, category="Engenharia")

    def test_directory_and_page_navigation(self):
        self.assertContains(self.client.get("/categorias/"), "Engenharia")
        category = reverse("category_detail", args=["Engenharia"])
        response = self.client.get(category, {"q": "Conteúdo"})
        self.assertContains(response, "7 publicações encontradas")
        self.assertContains(response, "q=Conte%C3%BAdo&amp;page=2")
        self.assertContains(self.client.get(category, {"q": "Conteúdo", "page": 2}), "Publicação 0")
        self.assertEqual(self.client.get(reverse("category_detail", args=["Ausente"])).status_code, 404)
        self.assertNotContains(response, self.draft.title)

    def test_archive_and_related_exclude_draft(self):
        self.assertContains(self.client.get("/arquivo/"), "2025")
        self.assertContains(self.client.get("/arquivo/2025/12/"), "9 publicações encontradas")
        self.assertEqual(self.client.get("/arquivo/2025/13/").status_code, 404)
        self.assertEqual(self.client.get("/arquivo/2024/").status_code, 404)
        detail = self.client.get(reverse("detail", args=[self.posts[0].pk]))
        self.assertContains(detail, "Artigos relacionados")
        self.assertContains(detail, "1 min de leitura")
        self.assertEqual(len(detail.context["related"]), 3)
        self.assertNotIn(self.posts[0], detail.context["related"])
        self.assertNotContains(detail, self.draft.title)

    def test_read_only_public_routes(self):
        for path in ["/artigos/", "/categorias/", "/categorias/Engenharia/", "/arquivo/", "/arquivo/2025/", "/arquivo/2025/12/"]:
            self.assertEqual(self.client.post(path).status_code, 405)


@skipUnless(settings.DEMO_MODE, "Hosted mode only")
class ExpandedHostedTests(SimpleTestCase):
    def test_directory_and_filter_pagination(self):
        self.assertContains(self.client.get("/categorias/"), "Engenharia")
        self.assertContains(self.client.get("/categorias/Engenharia/"), "5 publicações encontradas")
        self.assertEqual(self.client.get("/categorias/Ausente/").status_code, 404)
        first = self.client.get("/artigos/")
        self.assertContains(first, "12 publicações encontradas")
        self.assertContains(first, "Página 1 de 2")
        self.assertContains(first, "?page=2")
        second = self.client.get("/artigos/", {"page": 2})
        self.assertContains(second, "Indicadores com significado")
        self.assertNotContains(second, "Arquitetura que começa simples")
        self.assertContains(self.client.get("/artigos/", {"page": 99}), "Página 2 de 2")
        self.assertContains(self.client.get("/artigos/", {"page": "inválida"}), "Página 1 de 2")
        self.assertContains(self.client.get("/artigos/", {"q": "inexistente"}), "Nenhum artigo encontrado")

    def test_archive_and_related(self):
        archive = self.client.get("/arquivo/")
        self.assertContains(archive, "2026")
        self.assertContains(archive, "2025")
        self.assertContains(archive, "Janeiro")
        self.assertContains(self.client.get("/arquivo/2026/1/"), "3 publicações encontradas")
        self.assertContains(self.client.get("/arquivo/2025/"), "9 publicações encontradas")
        for path in ["/arquivo/2026/13/", "/arquivo/2026/0/", "/arquivo/0/", "/arquivo/9999/"]:
            self.assertEqual(self.client.get(path).status_code, 404)
        detail = self.client.get("/artigos/1/")
        self.assertContains(detail, "Artigos relacionados")
        self.assertContains(detail, "Contratos de API que evoluem")
        self.assertNotContains(detail, "Testes que explicam o produto")
        self.assertEqual(len(detail.context["related"]), 3)
        self.assertNotIn(1, [post["pk"] for post in detail.context["related"]])

    def test_new_public_routes_read_only(self):
        for path in ["/artigos/", "/categorias/", "/categorias/Engenharia/", "/arquivo/", "/arquivo/2025/", "/arquivo/2025/12/"]:
            self.assertEqual(self.client.post(path).status_code, 405)


@skipUnless(settings.DEMO_MODE, "Hosted mode only")
class RedEditionTests(SimpleTestCase):
    def test_carousel_and_collection(self):
        response = self.client.get("/")
        self.assertContains(response, "data-slide", count=3)
        self.assertContains(response, "Próximo destaque")
        self.assertContains(response, "PEP 20")
        self.assertContains(response, "static/editorial/site.js")

    def test_all_articles_have_original_art_and_source(self):
        from .demo import POSTS
        from django.contrib.staticfiles import finders
        for post in POSTS:
            with self.subTest(pk=post["pk"]):
                response = self.client.get(reverse("detail", args=[post["pk"]]))
                self.assertContains(response, post["source_url"])
                self.assertContains(response, post["art_alt"])
                self.assertContains(response, post["art"])
                self.assertTrue(finders.find(post["art"]))
                if post["quote"]:
                    self.assertContains(response, post["quote"])
