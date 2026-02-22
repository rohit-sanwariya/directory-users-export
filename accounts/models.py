from django.db import models
from directory.models import Directory


class Account(models.Model):
    directory = models.ForeignKey(
        Directory,
        on_delete=models.CASCADE,
        related_name="accounts",
        db_index=True,
    )

    username = models.CharField(max_length=150)
    email = models.EmailField()
    first_name = models.CharField(max_length=150, blank=True)
    last_name = models.CharField(max_length=150, blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["id"]
        constraints = [
            models.UniqueConstraint(
                fields=["directory", "username"],
                name="unique_username_per_directory",
            ),
            models.UniqueConstraint(
                fields=["directory", "email"],
                name="unique_email_per_directory",
            ),
        ]
        indexes = [
            models.Index(fields=["directory"]),
            models.Index(fields=["email"]),
            models.Index(fields=["username"]),
            models.Index(fields=["is_active"]),
        ]

    def __str__(self):
        return f"{self.username} ({self.directory.name})"