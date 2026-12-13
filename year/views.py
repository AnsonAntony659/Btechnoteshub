from django.shortcuts import render, get_object_or_404
from .models import Year
from subjects.models import Semester
from scheme.models import Scheme
from django.http import JsonResponse

def year_list(request, scheme_id):
    scheme = get_object_or_404(Scheme, id=scheme_id)

    years = Year.objects.filter(scheme=scheme)

    context = {
        "scheme": scheme,
        "years": years,
    }

    return render(
        request,
        "year/year_list.html",
        context,
    )





def year_detail(request, year_id):
    year = get_object_or_404(Year, id=year_id)

    semesters = Semester.objects.filter(year=year)

    return render(
        request,
        "year/year_detail.html",
        {
            "year": year,
            "semesters": semesters,
        },
    )



    # _------------------------------------------home show ------------------------


def all_year(request):
    
    year = Year.objects.select_related("scheme").all()

    context = {
        "Year" :year
    }

    return render(request,"year/all_year.html",context)

def get_years(request,scheme_id):

    years = Year.objects.filter(
        scheme_id=scheme_id,
        is_verified=True
    )

    year_data = [
        {
            "id": year.id,
            "name": year.name
        }
        for year in years
    ]

    return JsonResponse(year_data, safe=False)