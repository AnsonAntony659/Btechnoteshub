
from django.contrib import admin
from .models import QuestionPaper


@admin.register(QuestionPaper)
class QuestionPaperAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'subject',
        'exam_year',
        'exam_type',
        'uploaded_by',
        'uploaded_at',
    )

    list_filter = (
        'exam_year',
        'exam_type',
    )

    search_fields = (
        'subject__name',
        'exam_year',
    )
