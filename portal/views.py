from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from datetime import datetime


def home(request):
    courses = [
        "Data Structures",
        "Database Management Systems",
        "Operating Systems",
        "Computer Networks",
    ]

    context = {
        'total_courses': len(courses),
        'current_time': datetime.now(),
    }
    return render(request, 'home.html', context)


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def student(request):
    student_info = {
        'name': 'Sample Student',
        'roll_number': 'DEMO-001',
        'semester': 5,
        'branch': 'Computer Science and Engineering',
    }

    registered_courses = [
        'Data Structures',
        'Database Management Systems',
        'Operating Systems',
        'Computer Networks',
    ]

    context = {
        'student': student_info,
        'courses': registered_courses,
    }

    return render(request, 'student.html', context)
