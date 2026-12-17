from django.shortcuts import render,get_object_or_404
from django.http import JsonResponse
from students.models import Student
from .serializers import StudentSerializer,EmployeeSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.views import APIView
from employees.models import Employee
from django.http import Http404
from rest_framework import generics,mixins,viewsets
from blogs.models import Blogs,Comments
from blogs.serializer import BlogsSerializer,CommentsSerializers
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
        print(f"{serializer}")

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
    
    

        

# class Employees(APIView):
#     def get(self,request):
#         try:
#             employees = Employee.objects.all()
#         except Employee.DoesNotExist:
#             return Response(status =status.HTTP_400_BAD_REQUEST)
        
#         serializer = EmployeeSerializer(employees,many=True)
#         return Response(serializer.data,status = status.HTTP_200_OK)

#     def post(self,request):
#             serializer = EmployeeSerializer(data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data,status=status.HTTP_200_OK)
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    


# class EmployeeDetail(APIView):
#     def get_object(self,pk):
#         try:
#             employee = Employee.objects.get(pk=pk)
#             return employee
#         except Employee.DoesNotExist:
#             return Http404

#     def get(self,request,pk=None):

#         employee = self.get_object(pk)
#         serializer = EmployeeSerializer(employee)
#         return Response(serializer.data,status=status.HTTP_200_OK)

#     def put(self,request,pk=None):
#         employee=self.get_object(pk)

#         serializer = EmployeeSerializer(instance=employee,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_200_OK)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

#     def delete(self,request,pk=None):
#         employee=self.get_object(pk)

#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
    

#mixins with GenericAPIView
"""
class Employees(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def get(self,request):
        return self.list(request)

    def post(self,request):
        return self.create(request)


class EmployeeDetail(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def get(self,request,pk):
        return self.retrieve(request,pk)

    def put(self,request,pk):
        return self.update(request,pk)

    def delete(self,request,pk):
        return self.destroy(request,pk)

"""

"""
#generics
class Employees(generics.ListAPIView,generics.CreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

#or can use generics.RetrieveUpdateDestroyAPIView .
class EmployeeDetail(generics.RetrieveAPIView,generics.UpdateAPIView,generics.DestroyAPIView,):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    lookup_field = 'pk'

"""

# class EmployeeViewSet(viewsets.ViewSet):
#     def list(self,request):
#         queryset = Employee.objects.all()
#         serializer = EmployeeSerializer(queryset,many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)

#     def create(self,request):
#         serializer = EmployeeSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_200_OK)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

#     def retrieve(self,request,pk=None):
#         employee = get_object_or_404(Employee,pk=pk)

#         serializer = EmployeeSerializer(employee)

#         return Response(serializer.data,status=status.HTTP_200_OK)

#     def update(self,request,pk=None):
#         employee = get_object_or_404(Employee,pk=pk)

#         serializer = EmployeeSerializer(instance=employee,data=request.data)

#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_200_OK)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


#     def delete(self,request,pk=None):
#         employee = get_object_or_404(Employee,pk=pk)
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
    
class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


class BlogsViewSet(viewsets.ModelViewSet):
    queryset = Blogs.objects.all()
    serializer_class = BlogsSerializer

class CommentsViewSet(viewsets.ModelViewSet):
    queryset = Comments.objects.all()
    serializer_class = CommentsSerializers

