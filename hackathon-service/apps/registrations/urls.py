from django.urls import path
from . import views

urlpatterns = [
    path('<int:hackathon_id>/register/', views.RegisterForHackathonView.as_view(), name='register'),
    path('<int:hackathon_id>/status/', views.RegistrationStatusView.as_view(), name='reg-status'),
    path('<int:hackathon_id>/participants/', views.HackathonParticipantsView.as_view(), name='participants'),
]
