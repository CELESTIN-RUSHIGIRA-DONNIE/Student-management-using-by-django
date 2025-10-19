from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home_view(request):
    return render(request, 'Home/index.html')

def add_student_view(request):
    return render(request, 'students/add-student.html')

def edit_student_view(request):
    return render(request, 'students/edit-student.html')

def student_dashboard_view(request):
    return render(request, 'students/student-dashboard.html')


def students_view(request):
    return render(request, 'students/students.html')

def student_details_view(request):
    return render(request, 'students/student-details.html')