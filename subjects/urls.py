from django.urls import path
from . import views

urlpatterns = [
    path("departments/<int:course_id>/", views.all_departments, name="all_departments"),
    path("semesters/<int:year_id>/", views.semester_list, name="semester_list"),
    path("subjects/<int:semester_id>/",views.subject_list,name="subject_list"),

# ------------------------------list view in home --------------------
    path("all_departments",views.all_departments,name="all_departments"),
    path("all_semesters",views.all_semesters,name="all_semesters"),
    path("all_subjects",views.all_subjects,name="all_subjects"),

path("api/course/<int:course_id>/",views.get_departments,name="get_departments"),
path("api/year/<int:year_id>/", views.get_semesters, name="get_semesters"),
path("api/semester/<int:semester_id>/", views.get_subjects, name="get_subjects"),
]