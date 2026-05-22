from django.shortcuts import render
from django.http import HttpResponse as rHttpResponse

# Create your views here.

def home(request):
    return rHttpResponse("Hello World")