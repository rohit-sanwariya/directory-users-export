from .views import DirectoryAccountViewSet
from django.urls import path

account_list = DirectoryAccountViewSet.as_view({"get": "list"})
account_export_naive = DirectoryAccountViewSet.as_view({"get": "export_naive"})
account_export_stream = DirectoryAccountViewSet.as_view({"get": "export_stream"})

urlpatterns = [
    path(
        "directories/<int:directory_id>/accounts/",
        account_list,
        name="directory-accounts",
    ),
    path(
        "directories/<int:directory_id>/accounts/export/naive/",
        account_export_naive,
        name="directory-accounts-export-naive",
    ),
    path(
        "directories/<int:directory_id>/accounts/export/stream/",
        account_export_stream,
        name="directory-accounts-export-stream",
    ),
]