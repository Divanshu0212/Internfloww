from django.urls import path
from . import views

urlpatterns = [
    path('', views.JobAlertListCreateView.as_view(), name='alert-list'),
    path('<int:pk>/', views.JobAlertDetailView.as_view(), name='alert-detail'),
]
