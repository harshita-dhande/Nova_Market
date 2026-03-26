from django.contrib import admin
from .models import CustomUser, FreelancerProfile, BusinessProfile, Notification

admin.site.register(CustomUser)
admin.site.register(FreelancerProfile)
admin.site.register(BusinessProfile)
admin.site.register(Notification)
