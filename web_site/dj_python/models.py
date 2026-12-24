from django.db import models
from django.conf import settings


class Post(models.Model):
    title = models.CharField("Título", max_length=200)
    resumo = models.TextField("Resumo")
    content = models.TextField("Conteúdo")
    category = models.CharField("Categoria", max_length=60, default="Tecnologia")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    created_at = models.DateField(auto_now_add=True)
    published = models.BooleanField("Publicado", default=False)

    class Meta:
        ordering = ["-created_at", "-pk"]

    def __str__(self):
        return self.title
