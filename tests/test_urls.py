"""Test-only URL configuration for django-tron-payments."""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("django_tron_payments.urls")),
]