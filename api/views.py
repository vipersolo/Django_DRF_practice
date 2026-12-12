from django.shortcuts import render
from django.http import JsonResponse
from students.models import Student
from .serializers import StudentSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
# Create your views here.

# def students_view(request):
#     students = Student.objects.all()
#     student_list = list(students.values())
#     print(students)
#     return JsonResponse(student_list,safe=False)


@api_view(['GET'])
def students_view(request):
    if request.method == 'GET':
        students = Student.objects.all()

        students_converted = StudentSerializer(students,many=True)

        return Response(students_converted.data,status=200)
    