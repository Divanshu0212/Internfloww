from django.urls import path
from . import views

urlpatterns = [
    path('connections/', views.ConnectionListView.as_view(), name='connection-list'),
    path('connections/<int:pk>/', views.ConnectionActionView.as_view(), name='connection-action'),
    path('outreach/', views.OutreachListView.as_view(), name='outreach-list'),
    path('outreach/<int:pk>/', views.OutreachDetailView.as_view(), name='outreach-detail'),
    path('visualisation/', views.NetworkVisualisationView.as_view(), name='network-viz'),
]
