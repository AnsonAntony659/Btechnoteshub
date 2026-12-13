from django.urls import path
from . import views

urlpatterns = [
    path("<int:department_id>/", views.scheme_list, name="scheme_list"),
    path("",views.all_schemes,name="all_schemes"),

    path(
        'api/department/<int:department_id>/',
        views.get_schemes,
        name='get_schemes'
    ),

]