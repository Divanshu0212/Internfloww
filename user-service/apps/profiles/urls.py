from django.urls import path
from . import views

urlpatterns = [
    path('me/', views.ProfileDetailView.as_view(), name='profile-me'),
    path('<int:id>/', views.ProfileByIdView.as_view(), name='profile-detail'),
    path('skills/', views.SkillListView.as_view(), name='skill-list'),
    path('me/skills/', views.UserSkillView.as_view(), name='user-skills'),
    path('me/experiences/', views.ExperienceListCreateView.as_view(), name='experience-list'),
    path('me/experiences/<int:pk>/', views.ExperienceDetailView.as_view(), name='experience-detail'),
    path('me/education/', views.EducationListCreateView.as_view(), name='education-list'),
    path('me/projects/', views.ProjectListCreateView.as_view(), name='project-list'),
    path('me/projects/<int:pk>/', views.ProjectDetailView.as_view(), name='project-detail'),
    path('me/resume/upload/', views.ResumeUploadView.as_view(), name='resume-upload'),
]
