from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
 
def home(request):
    return HttpResponse("hello, world")

def about(request):
    return HttpResponse("this is the about page.")

def contact(request):
    return HttpResponse("this is the contact page.")