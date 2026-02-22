from rest_framework import viewsets
from rest_framework.exceptions import NotFound
from .models import Account
from .serializers import AccountSerializer
from directory.models import Directory

import csv
from django.http import HttpResponse, StreamingHttpResponse
from rest_framework.decorators import action

class Echo:
    def write(self, value):
        return value

class DirectoryAccountViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = AccountSerializer
    filterset_fields = ["is_active", "email", "username"]
    search_fields = ["username", "email", "first_name", "last_name"]
    ordering_fields = ["created_at", "username"]

    def get_queryset(self):
        directory_id = self.kwargs.get("directory_id")
        try:
            directory = Directory.objects.get(pk=directory_id)
        except Directory.DoesNotExist:
            raise NotFound("Directory not found")

        return Account.objects.filter(directory=directory)

    @action(detail=False, methods=["get"], url_path="export/naive")
    def export_naive(self, request, directory_id=None):
        queryset = self.get_queryset()

        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = (
            f'attachment; filename="directory_{directory_id}_accounts_naive.csv"'
        )

        writer = csv.writer(response)
        writer.writerow([
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "is_active",
            "created_at",
        ])

        for account in queryset:
            writer.writerow([
                account.id,
                account.username,
                account.email,
                account.first_name,
                account.last_name,
                account.is_active,
                account.created_at,
            ])

        return response

    @action(detail=False, methods=["get"], url_path="export/stream")
    def export_stream(self,request,directory_id=None):
        queryset = self.get_queryset().only(
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "is_active",
            "created_at",
        )
        pseudo_buffer = Echo()
        writer = csv.writer(pseudo_buffer)

        def generate_rows():
            yield writer.writerow([
                "id",
                "username",
                "email",
                "first_name",
                "last_name",
                "is_active",
                "created_at",
            ])

            for account in queryset.iterator(chunk_size=1000):
                yield writer.writerow([
                    account.id,
                    account.username,
                    account.email,
                    account.first_name,
                    account.last_name,
                    account.is_active,
                    account.created_at,
                ])
        response = StreamingHttpResponse(
            generate_rows(),
            content_type="text/csv"
        )
        response["Content-Disposition"] = (
            f'attachement;filename="directory_{directory_id}_accounts_stream.csv"'
        )

        return response
