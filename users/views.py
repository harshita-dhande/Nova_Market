from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm, FreelancerProfileForm, BusinessProfileForm
from .models import FreelancerProfile, BusinessProfile, Notification, CustomUser

def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            if user.role == 'FREELANCER':
                return redirect('freelancer_profile_setup')
            else:
                return redirect('business_profile_setup')
    else:
        form = CustomUserCreationForm()
    return render(request, 'users/signup.html', {'form': form})

@login_required
def freelancer_profile_setup(request):
    try:
        profile = request.user.freelancer_profile
    except FreelancerProfile.DoesNotExist:
        profile = None

    if request.method == 'POST':
        form = FreelancerProfileForm(request.POST, instance=profile)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            return redirect('freelancer_dashboard')
    else:
        form = FreelancerProfileForm(instance=profile)
    return render(request, 'users/freelancer_profile.html', {'form': form})

@login_required
def business_profile_setup(request):
    try:
        profile = request.user.business_profile
    except BusinessProfile.DoesNotExist:
        profile = None

    if request.method == 'POST':
        form = BusinessProfileForm(request.POST, instance=profile)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            return redirect('business_dashboard')
    else:
        form = BusinessProfileForm(instance=profile)
    return render(request, 'users/business_profile.html', {'form': form})

@login_required
def freelancer_dashboard(request):
    # Get applications by this freelancer
    profile = get_object_or_404(FreelancerProfile, user=request.user)
    applications = profile.applications.all().order_by('-applied_at')
    return render(request, 'users/freelancer_dashboard.html', {'applications': applications})

@login_required
def business_dashboard(request):
    profile = get_object_or_404(BusinessProfile, user=request.user)
    jobs = profile.jobs.all().order_by('-created_at')
    return render(request, 'users/business_dashboard.html', {'jobs': jobs})

@login_required
def dashboard_redirect(request):
    if request.user.role == 'FREELANCER':
        return redirect('freelancer_dashboard')
    else:
        return redirect('business_dashboard')

@login_required
def notifications_view(request):
    notifications = request.user.notifications.all().order_by('-created_at')
    request.user.notifications.filter(is_read=False).update(is_read=True)
    return render(request, 'users/notifications.html', {'notifications': notifications})
