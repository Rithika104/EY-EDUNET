from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import JobDescription

class JobDescriptionForm(forms.ModelForm):
    class Meta:
        model = JobDescription
        fields = ['title', 'description', 'required_skills']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'required_skills': forms.TextInput(attrs={'placeholder': 'Python, Django, NLP...'}),
        }

class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True

class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput())
        super().__init__(*args, **kwargs)
        self.widget.attrs.update({'multiple': True})

    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = [single_file_clean(data, initial)]
        return result

class ResumeUploadForm(forms.Form):
    resumes = MultipleFileField()

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    class Meta(UserCreationForm.Meta):
        fields = UserCreationForm.Meta.fields + ("email",)
