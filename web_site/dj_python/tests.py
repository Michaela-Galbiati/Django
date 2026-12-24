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
