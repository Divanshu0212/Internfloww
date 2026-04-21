from django.urls import path
from . import views

urlpatterns = [
    path('', views.ForumListView.as_view(), name='forum-list'),
    path('vote/', views.VoteView.as_view(), name='vote'),
    path('<slug:company_slug>/', views.ForumDetailView.as_view(), name='forum-detail'),
    path('<slug:company_slug>/threads/', views.ThreadListCreateView.as_view(), name='thread-list'),
    path('<slug:company_slug>/threads/<int:pk>/', views.ThreadDetailView.as_view(), name='thread-detail'),
    path('<slug:company_slug>/threads/<int:thread_id>/posts/', views.PostListCreateView.as_view(), name='post-list'),
]
