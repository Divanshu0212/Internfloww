from django.urls import path
from . import views

urlpatterns = [
    path('', views.ApplicationListCreateView.as_view(), name='application-list'),
    path('stats/', views.ApplicationStatsView.as_view(), name='application-stats'),
    path('<int:pk>/', views.ApplicationDetailView.as_view(), name='application-detail'),
    path('<int:pk>/stage/', views.ApplicationStageUpdateView.as_view(), name='application-stage'),
]
