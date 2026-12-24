from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "author", "created_at", "published")
    list_filter = ("published", "category")
    search_fields = ("title", "resumo")
    list_editable = ("published",)

admin.site.site_header = "Editorial | Gestão de conteúdo"
