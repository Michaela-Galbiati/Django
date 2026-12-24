from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from dj_python.demo import POSTS
from dj_python.models import Post


class Command(BaseCommand):
    help = "Cria artigos sintéticos em banco local, sem apagar conteúdo."

    @transaction.atomic
    def handle(self, *args, **kwargs):
        if settings.DEMO_MODE:
            raise CommandError("O modo hospedado não utiliza banco de dados.")
        author, created = get_user_model().objects.get_or_create(username="editor-ficticio")
        if created:
            author.set_unusable_password()
            author.save()
        for source in POSTS:
            post, created = Post.objects.get_or_create(title=source["title"], author=author, defaults={
                "resumo": source["resumo"], "content": source["content"],
                "category": source["category"], "published": True,
            })
            if created:
                Post.objects.filter(pk=post.pk).update(created_at=source["created_at"])
        self.stdout.write(self.style.SUCCESS("Artigos fictícios disponíveis."))
