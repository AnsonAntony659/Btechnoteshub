from django.http import JsonResponse 
from django.shortcuts import render, get_object_or_404
from .models import Department,Semester,Subject
from year.models import Year
from courses.models import Course

  
# ------------------------Semester LIST VIEW---------------------------

def semester_list(request, year_id):
    year = Year.objects.get(id=year_id)

    semesters = Semester.objects.filter(
        year=year
    )

    context = {
        "year": year,
        "semesters": semesters,
    }

    return render(
        request,
        "subjects/semester_list.html",
        context,
    )

# ---------------------------------SUBJECT LIST VIEW ----------------------------

def subject_list(request, semester_id):
    semester = get_object_or_404(Semester, id=semester_id)

    subjects = Subject.objects.filter(semester=semester)

    return render(
        request,
        "subjects/subject_list.html",
        {
            "semester": semester,
            "subjects": subjects,
        },
    )


# ____________________________________HOME VIEWS ADDING_______________________________

def all_departments(request, course_id=None):

    if course_id:
        departments = Department.objects.filter(
            course_id=course_id
        ).select_related("course")
    else:
        departments = Department.objects.select_related("course").all()

    context = {
        "departments": departments
    }

    return render(request, "subjects/all_departments.html", context)



def all_subjects(request):
    subjects = Subject.objects.select_related("semester").all()

    context = {
        "subjects" :subjects

    }

    return render(request,"subjects/all_subjects.html",context)

def all_semesters(request):
    semesters =Semester.objects.select_related("year").all()

    context ={
        "semesters":semesters
    }

    return render(request,"subjects/all_semesters.html",context)


   # DEPARTMENT API

def get_departments(request, course_id):

    departments = Department.objects.filter(
        course_id=course_id
    )

    department_data = [
        {
            "id": department.id,
            "name": department.name,
        }
        for department in departments
    ]

    return JsonResponse(department_data, safe=False)


# SEMESTER API

def get_semesters(request, year_id):

    semesters = Semester.objects.filter(
        year_id=year_id,
        is_verified=True
    )

    semester_data = [
        {
            "id": semester.id,
            "number": semester.number
        }
        for semester in semesters
    ]

    return JsonResponse(semester_data, safe=False)

def get_subjects(request, semester_id):

    subjects = Subject.objects.filter(
        semester_id=semester_id,
        is_verified=True
    )

    subject_data = [
        {
            "id": subject.id,
            "code": subject.code,
            "name": subject.name
        }
        for subject in subjects
    ]

    return JsonResponse(subject_data, safe=False)