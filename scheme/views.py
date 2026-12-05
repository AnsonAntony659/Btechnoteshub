from django.shortcuts import render
from .models import Scheme
from subjects.models import Department


def scheme_list(request, department_id):
    department = Department.objects.get(id=department_id)

    schemes = Scheme.objects.filter(
        department=department
    )

    context = {
        "department": department,
        "schemes": schemes,
    }

    return render(
        request,
        "scheme/scheme_list.html",
        context,
    )



def all_schemes(request):
    schemes = Scheme.objects.select_related(
        "department__course__university"
    ).all()

    context = {
        "schemes": schemes
    }

    return render(
        request,
        "scheme/all_schemes.html",
        context
    )