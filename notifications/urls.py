from django.urls import path
from .views import notification_list, notification_mark_read

urlpatterns = [
    path('', notification_list, name='notification-list'),
    path('read/<int:pk>/', notification_mark_read, name='notification-read'),
]
