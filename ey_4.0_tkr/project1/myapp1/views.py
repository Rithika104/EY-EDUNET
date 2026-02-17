from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    # return HttpResponse("hello TKR")
    return render(request, 'index.html')

def about(request):
    # return HttpResponse("hello TKR")
    return render(request, 'about.html')

def contact(request):
    # return HttpResponse("hello TKR")
    return render(request, 'contact.html')

def service(request):
    # return HttpResponse("hello TKR")
    return render(request, 'service.html')