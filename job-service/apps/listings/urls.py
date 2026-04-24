from django.urls import path
from . import views

urlpatterns = [
    path('', views.JobListView.as_view(), name='job-list'),
    path('my/', views.MyJobsView.as_view(), name='my-jobs'),
    path('recommended/', views.RecommendedJobsView.as_view(), name='job-recommended'),
    path('companies/', views.CompanyListView.as_view(), name='company-list'),
    path('companies/<slug:slug>/', views.CompanyDetailView.as_view(), name='company-detail'),
    path('tags/', views.TagListView.as_view(), name='tag-list'),
    path('<int:pk>/', views.JobDetailView.as_view(), name='job-detail'),
    path('<int:pk>/manage/', views.JobUpdateView.as_view(), name='job-manage'),
]
