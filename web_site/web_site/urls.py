from django.conf import settings
from django.contrib import admin
from django.urls import path
from dj_python import views

urlpatterns = [
    path("", views.home, name="home"),
    path("artigos/", views.articles, name="articles"),
    path("categorias/", views.categories, name="categories"),
    path("categorias/<path:category>/", views.category_detail, name="category_detail"),
    path("arquivo/", views.archive, name="archive"),
    path("arquivo/<int:year>/", views.archive_detail, name="archive_year"),
    path("arquivo/<int:year>/<int:month>/", views.archive_detail, name="archive_month"),
    path("artigos/<int:pk>/", views.detail, name="detail"),
]
if not settings.DEMO_MODE:
    urlpatterns.append(path("admin/", admin.site.urls))
