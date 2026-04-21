from django.urls import path
from . import views

urlpatterns = [
    path('', views.JournalListCreateView.as_view(), name='journal-list'),
    path('<int:pk>/', views.JournalDetailView.as_view(), name='journal-detail'),
]
