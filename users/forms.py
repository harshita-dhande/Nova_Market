from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, FreelancerProfile, BusinessProfile

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ('role',)

class FreelancerProfileForm(forms.ModelForm):
    class Meta:
        model = FreelancerProfile
        fields = ['bio', 'skills', 'portfolio_link', 'experience_years', 'hourly_rate']

class BusinessProfileForm(forms.ModelForm):
    class Meta:
        model = BusinessProfile
        fields = ['company_name', 'industry', 'company_description', 'website']
