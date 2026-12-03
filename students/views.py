from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def students(request):
    data =  [ {
        'id':1,
        'name':'vipersolo',
        'job':'less'

    } ]
    return HttpResponse(data) #HttpResponse needs iterable  string or byte (use JsonResponse)   