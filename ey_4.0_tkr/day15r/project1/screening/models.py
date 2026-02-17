from django.db import models
from django.contrib.auth.hashers import make_password, check_password

class Member(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    password = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def set_password(self, raw_password):
        self.password = make_password(raw_password)
    
    def check_password(self, raw_password):
        return check_password(raw_password, self.password)
    
    def __str__(self):
        return self.username


class Resume(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name='resumes')
    resume_file = models.FileField(upload_to='resumes/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    # Analysis results
    score = models.FloatField(null=True, blank=True)
    extracted_skills = models.TextField(blank=True)  # JSON string
    missing_skills = models.TextField(blank=True)  # JSON string
    recommendations = models.TextField(blank=True)
    analyzed = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.member.username}'s Resume - {self.uploaded_at.strftime('%Y-%m-%d')}"


class CompanyRequirement(models.Model):
    """Company's required skills for the position"""
    skill_name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, default='Technical')  # Technical, Soft Skills, etc.
    priority = models.IntegerField(default=1)  # 1-5, 5 being highest
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.skill_name} ({self.category})"
    
    class Meta:
        ordering = ['-priority', 'skill_name']
