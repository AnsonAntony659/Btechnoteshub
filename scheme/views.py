from django.shortcuts import render
from .models import Scheme
from subjects.models import Department
from django.http import JsonResponse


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

def get_schemes(request, department_id):

    schemes = Scheme.objects.filter(
        department_id=department_id,
        is_verified=True
    )

    scheme_data = [
        {
            "id": scheme.id,
            "name": scheme.name
        }
        for scheme in schemes
    ]

    return JsonResponse(scheme_data, safe=False)