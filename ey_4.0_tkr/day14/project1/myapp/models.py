from django.db import models
from django.contrib.auth.models import User

class Member(models.Model):
    ROLE_CHOICES = [
        ('recruiter', 'Hiring Recruiter'),
        ('candidate', 'Job Candidate'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='candidate')
    skills = models.TextField(blank=True, null=True)
    experience = models.TextField(blank=True, null=True)
    photo = models.ImageField(upload_to='profile_photos/')

    def __str__(self):
        return self.user.username

class Resume(models.Model):
    candidate_name = models.CharField(max_length=255)
    resume_file = models.FileField(upload_to='resumes/')
    ats_score = models.FloatField(default=0.0)
    skills = models.TextField(blank=True, null=True)
    experience = models.TextField(blank=True, null=True)
    job_description_context = models.TextField(blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_shortlisted = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.candidate_name} - {self.ats_score}"
