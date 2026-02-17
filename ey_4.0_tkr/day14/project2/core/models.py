from django.db import models
from django.contrib.auth.models import User

class JobDescription(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    required_skills = models.TextField(help_text="Enter skills separated by commas")
    created_at = models.DateTimeField(auto_now_add=True)
    recruiter = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

class Resume(models.Model):
    candidate_name = models.CharField(max_length=200)
    file = models.FileField(upload_to='resumes/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    job_description = models.ForeignKey(JobDescription, on_delete=models.CASCADE, related_name='resumes')
    extracted_text = models.TextField(blank=True, null=True)
    extracted_skills = models.TextField(blank=True, null=True)
    score = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.candidate_name} - {self.job_description.title}"

class CandidateRanking(models.Model):
    resume = models.OneToOneField(Resume, on_delete=models.CASCADE)
    rank = models.IntegerField()
    match_percentage = models.FloatField()

    class Meta:
        ordering = ['-match_percentage']
