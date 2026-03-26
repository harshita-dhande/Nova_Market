from django.urls import path
from . import views

urlpatterns = [
    path('jobs/', views.job_list, name='job_list'),
    path('jobs/<int:pk>/', views.job_detail, name='job_detail'),
    path('jobs/<int:pk>/apply/', views.apply_to_job, name='apply_to_job'),
    path('jobs/post/', views.post_job, name='post_job'),
    path('jobs/<int:job_pk>/applicants/', views.applicants_view, name='applicants_view'),
    path('applications/<int:app_pk>/status/<str:status>/', views.update_application_status, name='update_application_status'),
]
