from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from directory.models import Directory
from .models import SavedReport
from .tasks import generate_export


class TriggerExportView(APIView):

    def post(self, request, directory_id):
        try:
            directory = Directory.objects.get(pk=directory_id)
        except Directory.DoesNotExist:
            return Response({"error": "Directory not found"}, status=404)

        job = SavedReport.objects.create(directory=directory)

        generate_export.delay(job.id)

        return Response({
            "job_id": job.id,
            "status": job.status
        }, status=status.HTTP_202_ACCEPTED)

class ExportStatusView(APIView):

    def get(self, request, job_id):
        try:
            job = SavedReport.objects.get(pk=job_id)
        except SavedReport.DoesNotExist:
            return Response({"error": "Not found"}, status=404)

        return Response({
            "job_id": job.id,
            "status": job.status,
            "file_path": job.file_path,
            "error": job.error_message,
        })