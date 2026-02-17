from django.shortcuts import render, redirect
from django.http import HttpResponse
from . import models
# Create your views here.

def home(request):
    return render(request, "index.html")

def login(request):
    if request.method == "POST":
        #collecting data from the form
        username = request.POST.get("username")
        password = request.POST.get("password")
        #checking user
        user = models.User.objects.get(username=username, password=password)
        if user:
            request.session['user_id'] = user.username  
            return render(request, "index.html", {"username": username})
            return redirect('home')
        else:
            return redirect('login')
    return render(request, "login.html")

def register(request):
    if request.method == "POST":
        #collecting data from the form
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        if models.User.objects.filter(email=email).exists():
            return render(request, "register.html", {"error": "Email already exists"})

        #creating user
        user = models.User(username=username, email=email, password=password)
        user.save()
        return redirect('login')
    return render(request, "register.html")
        # # insert  data into database
        # user=models.User(
        # username=username,
        # email=email,
        # password=password
        # )

def logout(request):
    request.session.flush()
    return render(request, "login.html")