import csv
import os
from celery import shared_task
from django.utils import timezone
from django.conf import settings
from accounts.models import Account
from .models import SavedReport


@shared_task
def generate_export(job_id):
    job = SavedReport.objects.get(id=job_id)
    job.status = "PROCESSING"
    job.save(update_fields=["status"])

    try:
        directory = job.directory

        file_name = f"directory_{directory.id}_job_{job.id}.csv"
        file_path = os.path.join("media", file_name)

        os.makedirs("media", exist_ok=True)

        with open(file_path, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "id",
                "username",
                "email",
                "first_name",
                "last_name",
                "is_active",
                "created_at",
            ])

            queryset = Account.objects.filter(directory=directory).only(
                "id",
                "username",
                "email",
                "first_name",
                "last_name",
                "is_active",
                "created_at",
            )

            for account in queryset.iterator(chunk_size=2000):
                writer.writerow([
                    account.id,
                    account.username,
                    account.email,
                    account.first_name,
                    account.last_name,
                    account.is_active,
                    account.created_at,
                ])

        job.status = "COMPLETED"
        job.file_path = file_path
        job.completed_at = timezone.now()
        job.save(update_fields=["status", "file_path", "completed_at"])

    except Exception as e:
        job.status = "FAILED"
        job.error_message = str(e)
        job.save(update_fields=["status", "error_message"])