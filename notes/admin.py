
from django.contrib import admin
from .models import Note


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'subject',
        'uploaded_by',
        'status',
        'uploaded_at',
    )

    list_filter = (
        'status',
        'uploaded_at',
    )

    search_fields = (
        'title',
        'uploaded_by__username',
    )

    list_editable = (
        'status',
    )
