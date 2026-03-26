from django.urls import path
from . import views

urlpatterns = [
    path('inbox/', views.inbox, name='inbox'),
    path('inbox/<int:user_id>/', views.conversation_view, name='conversation'),
]
