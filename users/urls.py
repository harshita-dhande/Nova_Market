from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('profile/freelancer/', views.freelancer_profile_setup, name='freelancer_profile_setup'),
    path('profile/business/', views.business_profile_setup, name='business_profile_setup'),
    path('dashboard/freelancer/', views.freelancer_dashboard, name='freelancer_dashboard'),
    path('dashboard/business/', views.business_dashboard, name='business_dashboard'),
    path('dashboard/redirect/', views.dashboard_redirect, name='dashboard_redirect'),
    path('notifications/', views.notifications_view, name='notifications'),
]
