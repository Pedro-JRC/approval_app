"""
Views for the approvals app.

This module defines the various pages used to interact with the approval
workflow. Users can register, log in, create new approval requests, view
existing requests, and for authorized approvers, update the status of
requests. Each approval displays a timeline of status changes implemented
using a modern JavaScript library.
"""
from __future__ import annotations

from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import Group
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import ApprovalRequestForm, ApprovalStatusUpdateForm, RegisterForm
from .models import ApprovalRequest, ApprovalHistory


def register_view(request: HttpRequest) -> HttpResponse:
    """Handle user registration.

    Presents a form to create a new user. Upon successful registration the
    user is automatically logged in and redirected to the dashboard.
    """
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Automatically add the user to the "Solicitante" group if it exists
            requester_group = Group.objects.filter(name="Solicitante").first()
            if requester_group:
                user.groups.add(requester_group)
            login(request, user)
            messages.success(request, "Registro exitoso. ¡Bienvenido!")
            return redirect("dashboard")
    else:
        form = RegisterForm()
    return render(request, "approvals/register.html", {"form": form})


def login_view(request: HttpRequest) -> HttpResponse:
    """Custom login view that wraps Django's authentication logic.

    If the user is already authenticated they are redirected to the dashboard.
    """
    if request.user.is_authenticated:
        return redirect("dashboard")
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Credenciales incorrectas. Inténtalo de nuevo.")
    else:
        form = AuthenticationForm()
    return render(request, "approvals/login.html", {"form": form})


@login_required
def dashboard_view(request: HttpRequest) -> HttpResponse:
    """Display a list of approval requests.

    The dashboard shows all requests. In a more restrictive environment you
    could filter this list based on the current user's permissions.
    """
    approvals = ApprovalRequest.objects.all().select_related("created_by")
    return render(request, "approvals/dashboard.html", {"approvals": approvals})


@login_required
def create_approval_view(request: HttpRequest) -> HttpResponse:
    """Allow authenticated users to create a new approval request."""
    if request.method == "POST":
        form = ApprovalRequestForm(request.POST)
        if form.is_valid():
            approval = form.save(commit=False)
            approval.created_by = request.user
            approval.status = ApprovalRequest.ApprovalStatus.PENDING
            approval.save()
            # Create initial history entry
            approval.add_history(approval.status, request.user)
            messages.success(request, "La solicitud de aprobación ha sido creada.")
            return redirect("dashboard")
    else:
        form = ApprovalRequestForm()
    return render(request, "approvals/create_approval.html", {"form": form})


@login_required
def approval_detail_view(request: HttpRequest, pk: int) -> HttpResponse:
    """Show the details of a single approval request along with its timeline."""
    approval = get_object_or_404(ApprovalRequest, pk=pk)
    history_entries = approval.history_entries.select_related("changed_by")
    # Determine if the user can change status. This can be customized to check
    # specific group membership or permissions. Here we allow staff users or
    # members of a group named "Aprobador" to approve or reject.
    can_update = False
    if request.user.is_staff or request.user.groups.filter(name="Aprobador").exists():
        can_update = True

    if request.method == "POST" and can_update:
        form = ApprovalStatusUpdateForm(request.POST, instance=approval)
        if form.is_valid():
            old_status = approval.status
            updated_approval = form.save(commit=False)
            if updated_approval.status != old_status:
                updated_approval.save()
                # Create history entry
                approval.add_history(updated_approval.status, request.user)
                messages.success(request, "El estado de la solicitud ha sido actualizado.")
            return redirect("approval_detail", pk=approval.pk)
    else:
        form = ApprovalStatusUpdateForm(instance=approval)

    # Prepare timeline data for JSON serialization
    events = []
    for entry in history_entries:
        events.append({
            "id": entry.id,
            "content": entry.get_status_display(),
            "start": entry.changed_at.isoformat(),
            "by": entry.changed_by.username if entry.changed_by else "(sistema)",
        })

    return render(
        request,
        "approvals/approval_detail.html",
        {
            "approval": approval,
            "history_entries": history_entries,
            "can_update": can_update,
            "form": form,
            "timeline_events": events,
        },
    )


# API view to fetch history events as JSON (could be used by JS timeline)
@login_required
def approval_history_api(request: HttpRequest, pk: int) -> JsonResponse:
    approval = get_object_or_404(ApprovalRequest, pk=pk)
    history_entries = approval.history_entries.select_related("changed_by")
    events = [
        {
            "id": entry.id,
            "content": entry.get_status_display(),
            "start": entry.changed_at.isoformat(),
            "by": entry.changed_by.username if entry.changed_by else "(sistema)",
        }
        for entry in history_entries
    ]
    return JsonResponse(events, safe=False)