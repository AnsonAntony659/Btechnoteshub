from django.shortcuts import render
from django.http import JsonResponse
from .models import Course
from universities.models import University


def get_courses(request,university_id):
    university = University.objects.get(id=university_id)

    courses = Course.objects.filter(university=university)

    course_data = [
        {
            "id" : course.id,
            "name" : course.name
        }
        for course in courses
    ]
    return JsonResponse( course_data , safe = False )


def course_list(request, university_id):
    university = University.objects.get(id=university_id)

    courses = Course.objects.filter(
        university=university
    )

    context = {
        "university": university,
        "courses": courses,
    }

    return render(
        request,
        "courses/course_list.html",
        context,
    )

def all_courses(request):
    courses=Course.objects.select_related("university").all()

    context = {
        "courses" :courses
    }

    return render(request,"courses/all_courses.html",context)
