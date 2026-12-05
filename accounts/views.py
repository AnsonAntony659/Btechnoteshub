from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from .forms import RegisterForm, LoginForm
from django.contrib.auth.decorators import login_required

from universities.models import University
from courses.models import Course
from scheme.models import Scheme
from year.models import Year
from subjects.models import Subject, Semester, Department
from notes.models import Note


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("login")
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})


def user_login(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]

            user = authenticate(
                username=username,
                password=password
            )

            if user is not None:
                login(request, user)
                return redirect("home")

    else:
        form = LoginForm()

    return render(request, "accounts/login.html", {"form": form})


def user_logout(request):
    logout(request)
    return redirect("login")


@login_required
def accounts(request):
    data = {
        "universities": list(University.objects.values("id", "name")),
        "courses":      list(Course.objects.values("id", "name", "university_id")),
        "departments":  list(Department.objects.values("id", "name", "course_id")),
        "schemes":      list(Scheme.objects.values("id", "name", "department_id")),
        "years":        list(Year.objects.values("id", "number", "scheme_id")),
        "semesters":    list(Semester.objects.values("id", "number", "year_id")),
        "subjects":     list(Subject.objects.values("id", "code", "name", "semester_id")),
        "notes": [
            {"id": n.id, "title": n.title, "url": n.file.url, "subject_id": n.subject_id}
            for n in Note.objects.all()
        ],
    }
    return render(request, "accounts/home.html", {"data": data})