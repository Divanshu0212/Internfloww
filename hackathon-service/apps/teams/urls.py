from django.urls import path
from . import views

urlpatterns = [
    path('', views.TeamListCreateView.as_view(), name='team-list'),
    path('match/', views.TeamMatchingView.as_view(), name='team-match'),
    path('<int:pk>/', views.TeamDetailView.as_view(), name='team-detail'),
    path('<int:team_id>/join/', views.JoinTeamView.as_view(), name='team-join'),
    path('<int:team_id>/leave/', views.LeaveTeamView.as_view(), name='team-leave'),
]
