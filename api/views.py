from django.shortcuts import render
from django.http import JsonResponse
from students.models import Student
# Create your views here.

def students_view(request):
    students = Student.objects.all()
    student_list = list(students.values())
    print(students)
    return JsonResponse(student_list,safe=False)

