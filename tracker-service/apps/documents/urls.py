from django.urls import path
from . import views

urlpatterns = [
    path('<int:application_id>/', views.DocumentListView.as_view(), name='document-list'),
    path('<int:application_id>/upload/', views.DocumentUploadView.as_view(), name='document-upload'),
    path('delete/<int:pk>/', views.DocumentDeleteView.as_view(), name='document-delete'),
]
