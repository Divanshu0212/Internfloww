from django.urls import path
from . import views

urlpatterns = [
    path('', views.HackathonListCreateView.as_view(), name='hackathon-list'),
    path('<slug:slug>/', views.HackathonDetailView.as_view(), name='hackathon-detail'),
]
