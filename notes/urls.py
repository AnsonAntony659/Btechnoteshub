from django.urls import path
from . import views

urlpatterns = [

    path("", views.all_note_list, name="all_note_list"),

    path("<int:subject_id>/", views.note_list, name="note_list"),

    path("view/<int:note_id>/", views.view_note, name="view_note"),

    path("download/<int:note_id>/", views.download_note, name="download_note"),

    path("upload/", views.upload_note, name="upload_note"),

    path("my-uploads/", views.my_uploads, name="my_uploads"),

]