import os
import json
import re
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Member, Resume, CompanyRequirement
from .resume_analyzer import analyze_resume

def registration(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        
        # Check if email already exists
        if Member.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
            return render(request, 'registration.html')
        
        # Create new member
        member = Member(username=username, email=email, phone=phone)
        member.set_password(password)
        member.save()
        
        messages.success(request, 'Registration successful! Please login.')
        return redirect('login')
    
    return render(request, 'registration.html')


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            member = Member.objects.get(email=email)
            if member.check_password(password):
                # Set session
                request.session['member_id'] = member.id
                request.session['username'] = member.username
                messages.success(request, f'Welcome back, {member.username}!')
                return redirect('home')
            else:
                messages.error(request, 'Invalid email or password!')
        except Member.DoesNotExist:
            messages.error(request, 'Invalid email or password!')
    
    return render(request, 'login.html')


def logout_view(request):
    request.session.flush()
    messages.success(request, 'Logged out successfully!')
    return redirect('registration')


def home(request):
    # Check if user is logged in
    if 'member_id' not in request.session:
        return redirect('login')
    
    member = Member.objects.get(id=request.session['member_id'])
    
    if request.method == 'POST' and request.FILES.get('resume'):
        resume_file = request.FILES['resume']
        
        # Create resume record
        resume = Resume(member=member, resume_file=resume_file)
        resume.save()
        
        # Analyze resume
        try:
            analysis_result = analyze_resume(resume.resume_file.path)
            
            resume.score = analysis_result['score']
            resume.extracted_skills = json.dumps(analysis_result['found_skills'])
            resume.missing_skills = json.dumps(analysis_result['missing_skills'])
            resume.recommendations = json.dumps(analysis_result['recommendations'])
            resume.analyzed = True
            resume.save()
            
            messages.success(request, 'Resume analyzed successfully!')
            return redirect('results', resume_id=resume.id)
        except Exception as e:
            messages.error(request, f'Error analyzing resume: {str(e)}')
    
    # Get user's recent resumes
    recent_resumes = Resume.objects.filter(member=member, analyzed=True).order_by('-uploaded_at')[:5]
    
    context = {
        'username': member.username,
        'recent_resumes': recent_resumes
    }
    return render(request, 'home.html', context)


def results(request, resume_id):
    # Check if user is logged in
    if 'member_id' not in request.session:
        return redirect('login')
    
    member = Member.objects.get(id=request.session['member_id'])
    resume = Resume.objects.get(id=resume_id, member=member)
    
    context = {
        'username': member.username,
        'resume': resume,
        'score': resume.score,
        'found_skills': json.loads(resume.extracted_skills) if resume.extracted_skills else [],
        'missing_skills': json.loads(resume.missing_skills) if resume.missing_skills else [],
        'recommendations': json.loads(resume.recommendations) if resume.recommendations else []
    }
    
    return render(request, 'results.html', context)
