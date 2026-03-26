from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Message
from .forms import MessageForm
from users.models import CustomUser

@login_required
def inbox(request):
    # Get all users the current user has messaged or received messages from
    sent_to = Message.objects.filter(sender=request.user).values_list('receiver', flat=True)
    received_from = Message.objects.filter(receiver=request.user).values_list('sender', flat=True)
    
    user_ids = set(list(sent_to) + list(received_from))
    conversations = CustomUser.objects.filter(id__in=user_ids)
    
    return render(request, 'messaging/inbox.html', {'conversations': conversations})

@login_required
def conversation_view(request, user_id):
    other_user = get_object_or_404(CustomUser, id=user_id)
    messages = Message.objects.filter(
        (Q(sender=request.user) & Q(receiver=other_user)) |
        (Q(sender=other_user) & Q(receiver=request.user))
    ).order_by('timestamp')

    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.receiver = other_user
            message.save()
            return redirect('conversation', user_id=user_id)
    else:
        form = MessageForm()

    return render(request, 'messaging/conversation.html', {
        'other_user': other_user,
        'messages': messages,
        'form': form
    })
