# from django.http import HttpResponse

# def home(request):
#     return HttpResponse("<h1 align=center style='background:pink;color:black'>welcome to myapp</h1>")

from django.shortcuts import render

def home(request):
    return render(request,'myapp/index.html')

def about(request):
    context={
        'name':'kadiri knr',
        'age':20,
        'collage':'tkr collage',
        'hobbies':['freefire','cricket','football']
    }
    return render(request,'myapp/about.html',context)

def contact(request):
    return render(request,'myapp/contact.html')

def service(request):
    return render(request,'myapp/service.html')