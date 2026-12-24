from django.conf import settings
from django.contrib import admin
from django.urls import path
from dj_python import views

urlpatterns = [
    path("", views.home, name="home"),
    path("artigos/<int:pk>/", views.detail, name="detail"),
]
if not settings.DEMO_MODE:
    urlpatterns.append(path("admin/", admin.site.urls))
