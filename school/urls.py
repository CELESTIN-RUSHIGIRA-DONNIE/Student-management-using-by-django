from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('students/', views.students_view, name='students'),
    path('students/add/', views.add_student_view, name='add_student'),
    path('students/edit/', views.edit_student_view, name='edit_student'),
    path('students/dashboard/', views.student_dashboard_view, name='student_dashboard'),
    path('students/details/', views.student_details_view, name='student_details'),
]
