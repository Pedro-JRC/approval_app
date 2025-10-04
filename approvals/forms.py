"""
Forms for the approvals app.

Define user-facing forms for creating and updating approval requests as well as
registering new users.
"""
from __future__ import annotations

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import ApprovalRequest


class ApprovalRequestForm(forms.ModelForm):
    """Form used to create new approval requests."""

    class Meta:
        model = ApprovalRequest
        fields = ["title", "description"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Título"}),
            "description": forms.Textarea(attrs={"class": "form-control", "placeholder": "Descripción"}),
        }


class ApprovalStatusUpdateForm(forms.ModelForm):
    """Form used by approvers to change the status of an approval request."""

    class Meta:
        model = ApprovalRequest
        fields = ["status"]
        widgets = {
            "status": forms.Select(attrs={"class": "form-select"}),
        }


class RegisterForm(UserCreationForm):
    """Form for registering new users."""

    email = forms.EmailField(required=False, widget=forms.EmailInput(attrs={"class": "form-control", "placeholder": "Correo electrónico"}))

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]
        widgets = {
            "username": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nombre de usuario"}),
            "password1": forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Contraseña"}),
            "password2": forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Confirmar contraseña"}),
        }