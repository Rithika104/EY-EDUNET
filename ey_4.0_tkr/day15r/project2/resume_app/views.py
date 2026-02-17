from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegisterForm, ResumeForm
from .models import Resume
from .utils import evaluate_resume
from .learning_data import LEARNING_DATA
import os

def index(request):
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'index.html')

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now log in.')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'registration.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('register')

@login_required
def home(request):
    latest_resume = Resume.objects.filter(user=request.user).order_by('-uploaded_at').first()
    return render(request, 'home.html', {'latest_resume': latest_resume})


@login_required
def analyzer(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST, request.FILES)
        if form.is_valid():
            # Remove previous resumes for this user
            Resume.objects.filter(user=request.user).delete()
            
            resume = form.save(commit=False)
            resume.user = request.user
            resume.save()

            
            # Evaluate
            score, found, missing, recommendations = evaluate_resume(resume.file.path)
            resume.score = score
            resume.skills_found = found
            resume.skills_missing = missing
            resume.recommendations = recommendations
            resume.save()
            
            messages.success(request, "Resume uploaded and analyzed successfully!")
            return redirect('analyzer')
    else:
        form = ResumeForm()
        
    latest_resume = Resume.objects.filter(user=request.user).order_by('-uploaded_at').first()
    return render(request, 'analyzer.html', {'form': form, 'latest_resume': latest_resume})
@login_required
def learning_hub(request):
    skills = [k.title() for k in LEARNING_DATA.keys()]
    levels = ['Beginner', 'Intermediate', 'Advance']
    return render(request, 'learning_hub.html', {'skills': skills, 'levels': levels})



@login_required
def learning_detail(request, skill, level):
    skill = skill.lower()
    level = level.lower()
    
    skill_data = LEARNING_DATA.get(skill, {})
    lesson = skill_data.get(level)
    
    if not lesson:
        messages.error(request, f"Course content for {skill} ({level}) not found.")
        return redirect('analyzer')
        
    return render(request, 'learning_detail.html', {
        'skill': skill,
        'level': level,
        'lesson': lesson
    })



