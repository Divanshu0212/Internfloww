from django.urls import path
from . import views

urlpatterns = [
    path('<int:hackathon_id>/submissions/', views.SubmissionListCreateView.as_view(), name='submission-list'),
    path('submissions/<int:pk>/', views.SubmissionDetailView.as_view(), name='submission-detail'),
    path('<int:hackathon_id>/rubrics/', views.JudgingRubricView.as_view(), name='rubric-list'),
    path('submissions/<int:submission_id>/score/', views.ScoreSubmissionView.as_view(), name='score-submission'),
    path('<int:hackathon_id>/leaderboard/', views.LeaderboardView.as_view(), name='leaderboard'),
]
