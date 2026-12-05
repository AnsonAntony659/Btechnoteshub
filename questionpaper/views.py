
from django.shortcuts import render, get_object_or_404
from django.http import FileResponse

from .models import QuestionPaper
from subjects.models import Subject


# ---------------- ALL QUESTION PAPERS ----------------

def all_question_papers(request):

    papers = QuestionPaper.objects.select_related(
        'subject',
        'uploaded_by'
    ).all()

    context = {
        'papers': papers,
    }

    return render(
        request,
        'questionpaper/all_question_papers.html',
        context
    )


# ---------------- PAPERS BY SUBJECT ----------------

def subject_question_papers(request, subject_id):

    subject = get_object_or_404(
        Subject,
        id=subject_id
    )

    papers = QuestionPaper.objects.filter(
        subject=subject
    )

    context = {
        'subject': subject,
        'papers': papers,
    }

    return render(
        request,
        'questionpaper/subject_question_papers.html',
        context
    )


# ---------------- VIEW QUESTION PAPER ----------------

def view_question_paper(request, paper_id):

    paper = get_object_or_404(
        QuestionPaper,
        id=paper_id
    )

    return FileResponse(
        paper.file.open('rb'),
        content_type='application/pdf'
    )

# ---------------- DOWNLOAD QUESTION PAPER ----------------

def download_question_paper(request, paper_id):

    paper = get_object_or_404(
        QuestionPaper,
        id=paper_id
    )

    return FileResponse(
        paper.file.open('rb'),
        as_attachment=True,
        filename=paper.file.name.split('/')[-1]
    )