from universities.models import University
from django.shortcuts import render, get_object_or_404
from django.http import FileResponse
from .models import Note
from subjects.models import Subject
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from .forms import NoteUploadForm


# -------------------- MY UPLOADS --------------------

@login_required
def my_uploads(request):

    notes = Note.objects.filter(
        uploaded_by=request.user
    ).select_related(
        "subject"
    ).order_by("-uploaded_at")

    context = {
        "notes": notes,
    }

    return render(
        request,
        "notes/my_uploads.html",
        context
    )


# -------------------- STUDENT NOTE UPLOAD --------------------

@login_required
def upload_note(request):

    if request.method == 'POST':

        form = NoteUploadForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            note = form.save(commit=False)

            note.uploaded_by = request.user
            note.status = 'Pending'

            note.save()

            return redirect('my_uploads')

    else:
        form = NoteUploadForm()

    context = {
        'form': form,
        'universities' : University.objects.filter(is_verified=True),
    }

    return render(
        request,
        'notes/upload_note.html',
        context
    )


# -------------------- ALL NOTES VIEW --------------------

def all_note_list(request):

    notes = Note.objects.select_related(
        "subject",
        "uploaded_by"
    ).filter(status="Approved")

    context = {
        "notes": notes,
    }

    return render(
        request,
        "notes/all_note_list.html",
        context
    )


# -------------------- NOTES LIST VIEW --------------------

def note_list(request, subject_id):

    subject = get_object_or_404(
        Subject,
        id=subject_id
    )

    notes = Note.objects.filter(
        subject=subject,
        status="Approved"
    )

    context = {
        "subject": subject,
        "notes": notes,
    }

    return render(
        request,
        "notes/note_list.html",
        context
    )


# -------------------- VIEW NOTE --------------------

def view_note(request, note_id):

    note = get_object_or_404(
        Note,
        id=note_id,
        status="Approved"
    )

    return FileResponse(
        note.file.open("rb"),
        content_type="application/pdf"
    )


# -------------------- DOWNLOAD NOTE --------------------

def download_note(request, note_id):

    note = get_object_or_404(
        Note,
        id=note_id,
        status="Approved"
    )

    return FileResponse(
        note.file.open("rb"),
        as_attachment=True,
        filename=note.file.name.split("/")[-1]
    )
