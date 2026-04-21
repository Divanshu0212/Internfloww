from django.urls import path
from . import views

urlpatterns = [
    path('', views.FullTextSearchView.as_view(), name='job-search'),
]
