"""Test-only URL configuration for django-tron-payments."""

from django.urls import include, path

urlpatterns = [
    path("", include("django_tron_payments.urls")),
]
