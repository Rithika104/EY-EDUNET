from django import forms
from django.contrib.auth.models import User
from .models import Member

class RegistrationForm(forms.ModelForm):
    ROLE_CHOICES = [
        ('recruiter', 'Hiring Recruiter'),
        ('candidate', 'Job Candidate'),
    ]
    
    username = forms.CharField(max_length=150, widget=forms.TextInput(attrs={'class': 'form-control form-control-icon', 'placeholder': 'johndoe'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control form-control-icon', 'placeholder': 'name@example.com'}))
    phone_number = forms.CharField(max_length=15, widget=forms.TextInput(attrs={'class': 'form-control form-control-icon', 'placeholder': '+1 234 567 890'}))
    role = forms.ChoiceField(choices=ROLE_CHOICES, widget=forms.Select(attrs={'class': 'form-control form-control-icon'}))
    skills = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control form-control-icon', 'placeholder': 'Python, Django, AWS...', 'rows': 3}))
    experience = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control form-control-icon', 'placeholder': 'e.g. 5 Years'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control form-control-icon', 'placeholder': '••••••••'}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control form-control-icon', 'placeholder': '••••••••'}))
    photo = forms.ImageField(widget=forms.FileInput(attrs={'class': 'form-control form-control-icon'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match!")
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
            Member.objects.create(
                user=user,
                phone_number=self.cleaned_data['phone_number'],
                role=self.cleaned_data['role'],
                skills=self.cleaned_data['skills'],
                experience=self.cleaned_data['experience'],
                photo=self.cleaned_data['photo']
            )
        return user

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username or Login ID'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'}))

class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True

class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput())
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = single_file_clean(data, initial)
        return result

class ResumeUploadForm(forms.Form):
    job_description = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control', 
            'placeholder': 'Paste the Job Description here (e.g., Required skills, years of experience...)',
            'rows': 5
        }),
        required=True,
        label="Target Job Description"
    )
    resumes = MultipleFileField(label="Select Resumes (PDF/Text)", required=True)
