from django.urls import path

from .views import StudentCreateView
from .views import StudentListView, StudentDetailView, StudentUpdateView, StudentDeleteView

urlpatterns = [

    path(

        "",

        StudentCreateView.as_view(),

        name="student_create"

    ),
    
    path(
        "students/",
        StudentListView.as_view(),
        name="student_list"
    ),
    path(
        "student/<int:pk>/",
        StudentDetailView.as_view(),
        name="student_detail"
    ),
    path(

    "student/update/<int:pk>/",

    StudentUpdateView.as_view(),

    name="student_update"

),
    path(
        "student/delete/<int:pk>/",
        StudentDeleteView.as_view(),
        name="student_delete"
    ),

]