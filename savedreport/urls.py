from django.urls import path
from .views import TriggerExportView, ExportStatusView

urlpatterns = [
    path(
        "directories/<int:directory_id>/export/",
        TriggerExportView.as_view(),
    ),
    path(
        "exports/<int:job_id>/",
        ExportStatusView.as_view(),
    ),
]