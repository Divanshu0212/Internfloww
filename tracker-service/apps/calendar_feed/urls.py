from django.urls import path
from . import views

urlpatterns = [
    path('ical/', views.CalendarFeedView.as_view(), name='calendar-ical'),
    path('events/', views.CalendarEventsView.as_view(), name='calendar-events'),
]
