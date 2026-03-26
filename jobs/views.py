from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Job, Application
from .forms import JobForm, ApplicationForm
from users.models import BusinessProfile, FreelancerProfile, Notification

def job_list(request):
    jobs = Job.objects.filter(is_active=True).order_by('-created_at')
    return render(request, 'jobs/job_list.html', {'jobs': jobs})

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    has_applied = False
    if request.user.is_authenticated and request.user.role == 'FREELANCER':
        try:
            profile = request.user.freelancer_profile
            has_applied = Application.objects.filter(job=job, freelancer=profile).exists()
        except FreelancerProfile.DoesNotExist:
            pass
    return render(request, 'jobs/job_detail.html', {'job': job, 'has_applied': has_applied})

@login_required
def apply_to_job(request, pk):
    if request.user.role != 'FREELANCER':
        return redirect('job_list')
    
    job = get_object_or_404(Job, pk=pk)
    profile = get_object_or_404(FreelancerProfile, user=request.user)

    if Application.objects.filter(job=job, freelancer=profile).exists():
        return redirect('job_detail', pk=pk)

    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.freelancer = profile
            application.save()
            
            # Notify business
            Notification.objects.create(
                user=job.business.user,
                message=f"New application received for your job: {job.title}"
            )
            return redirect('freelancer_dashboard')
    else:
        form = ApplicationForm()
    return render(request, 'jobs/apply.html', {'form': form, 'job': job})

@login_required
def post_job(request):
    if request.user.role != 'BUSINESS':
        return redirect('job_list')
    
    profile = get_object_or_404(BusinessProfile, user=request.user)
    
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.business = profile
            job.save()
            return redirect('business_dashboard')
    else:
        form = JobForm()
    return render(request, 'jobs/post_job.html', {'form': form})

@login_required
def applicants_view(request, job_pk):
    job = get_object_or_404(Job, pk=job_pk, business__user=request.user)
    applicants = job.applications.all().order_by('-applied_at')
    return render(request, 'jobs/applicants.html', {'job': job, 'applicants': applicants})

@login_required
def update_application_status(request, app_pk, status):
    application = get_object_or_404(Application, pk=app_pk, job__business__user=request.user)
    if status in ['ACCEPTED', 'REJECTED']:
        application.status = status
        application.save()
        
        # Notify freelancer
        Notification.objects.create(
            user=application.freelancer.user,
            message=f"Your application for '{application.job.title}' was {status.lower()}."
        )
    return redirect('applicants_view', job_pk=application.job.pk)
