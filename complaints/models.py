from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


class Complaint(models.Model):

    # =========================
    # STATUS CHOICES (IMPORTANT)
    # =========================
    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("in_progress", "In Progress"),
        ("resolved", "Resolved"),
    )

    # =========================
    # CATEGORY CHOICES
    # =========================
    CATEGORY_CHOICES = (
        ("hardware", "Hardware"),
        ("software", "Software"),
        ("network", "Network"),
        ("other", "Other"),
    )

    # =========================
    # COMPLAINT FIELDS
    # =========================
    title = models.CharField(max_length=200)
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )
    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="complaints"
    )

    assigned_staff = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_complaints"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    # =========================
    # STRING REPRESENTATION
    # =========================
    def __str__(self):
        return f"{self.title} ({self.get_status_display()})"