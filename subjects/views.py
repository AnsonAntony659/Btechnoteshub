from django.http import JsonResponse 
from django.shortcuts import render, get_object_or_404
from .models import Department,Semester,Subject
from year . models import Year
from courses.models import Course

# ----------------------------Department list view ---------------------------
def department_list(request, course_id):
    course = Course.objects.get(id=course_id)

    departments = Department.objects.filter(
        course=course
    )

    context = {
        "course": course,
        "departments": departments,
    }

    return render(
        request,
        "subjects/department_list.html",
        context,
    )  
 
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

def all_departments(request):
    departments = Department.objects.select_related("course").all()

    context = {
        "departments" :departments

    }
    return render(request,"subjects/all_departments.html",context)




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

def get_departments(request,course_id):
    departments=Department.objects.filter(course_id=course_id)

    department_data = [
        {
            "id" : department.id,
            "name" : department.name,
        }
        for department in departments 
        ]
    return JsonResponse(department_data,safe=False)