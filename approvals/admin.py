"""
Admin configuration for the approvals app.

Registers models and customizes their appearance in the Django admin site.
"""
from __future__ import annotations

from django.contrib import admin
from .models import ApprovalRequest, ApprovalHistory


class ApprovalHistoryInline(admin.TabularInline):
    model = ApprovalHistory
    extra = 0
    readonly_fields = ("status", "changed_by", "changed_at")
    can_delete = False


@admin.register(ApprovalRequest)
class ApprovalRequestAdmin(admin.ModelAdmin):
    list_display = ("title", "created_by", "status", "created_at", "updated_at")
    list_filter = ("status", "created_at")
    search_fields = ("title", "description", "created_by__username")
    readonly_fields = ("created_at", "updated_at")
    inlines = [ApprovalHistoryInline]


@admin.register(ApprovalHistory)
class ApprovalHistoryAdmin(admin.ModelAdmin):
    list_display = ("approval_request", "status", "changed_by", "changed_at")
    list_filter = ("status", "changed_at")
    search_fields = ("approval_request__title", "changed_by__username")
    readonly_fields = ("approval_request", "status", "changed_by", "changed_at")