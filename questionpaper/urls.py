
from django.urls import path
from . import views

urlpatterns = [

    # All question papers
    path(
        '',
        views.all_question_papers,
        name='all_question_papers'
    ),

    # Question papers belonging to a subject
    path(
        'subject/<int:subject_id>/',
        views.subject_question_papers,
        name='subject_question_papers'
    ),

    # View a question paper PDF
    path(
        'view/<int:paper_id>/',
        views.view_question_paper,
        name='view_question_paper'
    ),

path(
    'download/<int:paper_id>/',
    views.download_question_paper,
    name='download_question_paper'
),
]
