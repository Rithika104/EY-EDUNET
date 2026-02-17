from django import forms
from django.contrib.auth.models import User
from .models import Profile, Resume

class UserRegisterForm(forms.ModelForm):
    email = forms.EmailField()
    phone = forms.CharField(max_length=15, required=True)
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'password']

    def clean_confirm_password(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')
        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match")
        return confirm_password

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
            profile = user.profile
            profile.phone = self.cleaned_data.get('phone')
            profile.save()
        return user

class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['file']
