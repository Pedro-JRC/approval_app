"""
Models for the approvals app.

The core of the application is the ApprovalRequest model which represents an
item that needs to be approved. Each request records its status and tracks
history via the ApprovalHistory model. History entries capture changes to the
status along with the user who made the change and the timestamp.
"""
from __future__ import annotations

from django.conf import settings
from django.db import models
from django.utils import timezone


class ApprovalRequest(models.Model):
    """A request requiring approval.

    Attributes:
        title: A short summary of the request.
        description: Detailed information about the request.
        status: The current status of the approval request. Valid values
            are defined in :class:`ApprovalStatus`.
        created_by: The user who created the request.
        created_at: Timestamp when the request was created.
        updated_at: Timestamp when the request was last modified.
    """

    class ApprovalStatus(models.TextChoices):
        PENDING = "PENDING", "Pendiente"
        APPROVED = "APPROVED", "Aprobado"
        REJECTED = "REJECTED", "Rechazado"
        CANCELLED = "CANCELLED", "Cancelado"

    title: str = models.CharField(max_length=255)
    description: str = models.TextField()
    status: str = models.CharField(
        max_length=20,
        choices=ApprovalStatus.choices,
        default=ApprovalStatus.PENDING,
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="approvals_created",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.title} ({self.get_status_display()})"

    def add_history(self, status: str, changed_by: settings.AUTH_USER_MODEL) -> None:
        """Create a new history entry for this approval request.

        Args:
            status: The new status.
            changed_by: The user who changed the status.
        """
        ApprovalHistory.objects.create(
            approval_request=self,
            status=status,
            changed_by=changed_by,
            changed_at=timezone.now(),
        )


class ApprovalHistory(models.Model):
    """History of status changes for approval requests."""

    approval_request = models.ForeignKey(
        ApprovalRequest,
        on_delete=models.CASCADE,
        related_name="history_entries",
    )
    status: str = models.CharField(
        max_length=20,
        choices=ApprovalRequest.ApprovalStatus.choices,
    )
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    changed_at = models.DateTimeField()

    class Meta:
        ordering = ["changed_at"]

    def __str__(self) -> str:
        return f"{self.approval_request.title}: {self.get_status_display()} at {self.changed_at:%Y-%m-%d %H:%M}"