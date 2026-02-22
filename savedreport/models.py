from django.db import models
from directory.models import Directory


class SavedReport(models.Model):
    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("PROCESSING", "Processing"),
        ("COMPLETED", "Completed"),
        ("FAILED", "Failed"),
    ]

    directory = models.ForeignKey(
        Directory,
        on_delete=models.CASCADE,
        related_name="export_jobs",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING",
    )

    file_path = models.CharField(max_length=500, blank=True, null=True)
    error_message = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["directory"]),
            models.Index(fields=["status"]),
        ]

    def __str__(self):
        return f"ExportJob {self.id} ({self.status})"