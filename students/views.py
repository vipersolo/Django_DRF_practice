from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def students(request):
    data = {
        'id':1,
        'name':'vipersolo',
        'job':'less'

    }
    return HttpResponse(f"data passed: {data}")