"""
URL declarations for the approvals app.

The root of the app presents the dashboard. Additional views allow users to
create approval requests, view details, register, log in, and log out. An API
endpoint returns JSON data for timeline events.
"""
from __future__ import annotations

from django.contrib.auth.views import LogoutView
from django.urls import path

from . import views


urlpatterns = [
    path("", views.dashboard_view, name="dashboard"),
    path("registro/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("solicitud/nueva/", views.create_approval_view, name="create_approval"),
    path("solicitud/<int:pk>/", views.approval_detail_view, name="approval_detail"),
    path("api/solicitud/<int:pk>/historial/", views.approval_history_api, name="approval_history_api"),
]