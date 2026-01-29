from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Notification

@login_required
@login_required
def notification_list(request):
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    return render(request, "notifications/list.html", {"notifications": notifications})
@login_required
def notification_mark_read(request, pk):
    notif = Notification.objects.get(id=pk, user=request.user)
    notif.is_read = True
    notif.save()
    return redirect('notification-list')
