from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.

def students_view(request):
    data = {
        'id':1,
        'name':'vipersolo',
        'home':'less soon'
    }
    return JsonResponse(data)