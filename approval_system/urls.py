"""
URL configuration for the approval_system project.

This module maps URLs to views. The root of the site redirects to the
approvals dashboard. Admin URLs are available at `/admin/`.
"""
from __future__ import annotations

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("approvals.urls")),
]