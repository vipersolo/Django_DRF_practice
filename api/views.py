from django.shortcuts import render
from django.http import JsonResponse
from students.models import Student
from .serializers import StudentSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
# Create your views here.

# def students_view(request):
#     students = Student.objects.all()
#     student_list = list(students.values())
#     print(students)
#     return JsonResponse(student_list,safe=False)


@api_view(['GET','POST'])
def students_view(request):
    if request.method == 'GET':
        students = Student.objects.all()

        students_converted = StudentSerializer(students,many=True)

        return Response(students_converted.data,status=200)

    elif request.method == 'POST':

        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status = status.HTTP_200_OK)
        print(serializer.errors)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    


@api_view(['GET','PUT','DELETE'])
def student_detail_view(request, pk=None):
    if  request.method == 'GET':
        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return Response(status = status.HTTP_400_BAD_REQUEST)

        serializer = StudentSerializer(student)

        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'PUT':
        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return Response(status=status.HTTP_400_BAD_REQUEST)

        serializer = StudentSerializer(instance=student,data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        student.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)
    
    

        
    