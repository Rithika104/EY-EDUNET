from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import JobDescription, Resume, CandidateRanking
from .forms import JobDescriptionForm, ResumeUploadForm, UserRegistrationForm
from .nlp_utils import extract_text_from_pdf, extract_text_from_docx, extract_skills, calculate_similarity
from django.contrib.auth import login
import os

@login_required
def dashboard(request):
    jds = JobDescription.objects.filter(recruiter=request.user)
    return render(request, 'core/dashboard.html', {'jds': jds})

@login_required
def create_jd(request):
    if request.method == 'POST':
        form = JobDescriptionForm(request.POST)
        if form.is_valid():
            jd = form.save(commit=False)
            jd.recruiter = request.user
            jd.save()
            return redirect('dashboard')
    else:
        form = JobDescriptionForm()
    return render(request, 'core/create_jd.html', {'form': form})

@login_required
def upload_resumes(request, jd_id):
    jd = get_object_or_404(JobDescription, id=jd_id, recruiter=request.user)
    if request.method == 'POST':
        form = ResumeUploadForm(request.POST, request.FILES)
        files = request.FILES.getlist('resumes')
        if form.is_valid():
            skill_list = [s.strip() for s in jd.required_skills.split(',')]
            for f in files:
                ext = os.path.splitext(f.name)[1].lower()
                text = ""
                if ext == '.pdf':
                    text = extract_text_from_pdf(f)
                elif ext == '.docx':
                    text = extract_text_from_docx(f)
                
                skills = extract_skills(text, skill_list)
                score = calculate_similarity(jd.description + " " + jd.required_skills, text)
                
                resume = Resume.objects.create(
                    candidate_name=os.path.splitext(f.name)[0],
                    file=f,
                    job_description=jd,
                    extracted_text=text,
                    extracted_skills=", ".join(skills),
                    score=score
                )
            return redirect('jd_results', jd_id=jd.id)
    else:
        form = ResumeUploadForm()
    return render(request, 'core/upload_resumes.html', {'form': form, 'jd': jd})

@login_required
def jd_results(request, jd_id):
    jd = get_object_or_404(JobDescription, id=jd_id, recruiter=request.user)
    resumes = Resume.objects.filter(job_description=jd).order_by('-score')
    return render(request, 'core/jd_results.html', {'jd': jd, 'resumes': resumes})

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegistrationForm()
    return render(request, 'core/register.html', {'form': form})
