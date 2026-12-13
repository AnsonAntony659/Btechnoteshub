from django.urls import path
from . import views

urlpatterns = [
    path("",views.all_courses,name="all_courses"),
    path("<int:university_id>/", views.course_list, name="course_list"),
    path(
    "api/university/<int:university_id>/",
    views.get_courses,
    name="get_courses"
),

] 