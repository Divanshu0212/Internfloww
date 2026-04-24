from rest_framework import generics, permissions, filters, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend
from .models import Job, Company, Tag
from .serializers import (
    JobListSerializer, JobDetailSerializer, JobCreateSerializer,
    CompanySerializer, TagSerializer
)
from config.permissions import IsCompanyOrReadOnly
import requests
from django.conf import settings


class JobListView(generics.ListCreateAPIView):
    """List all active jobs with filtering, or create a new job (company only)."""
    queryset = Job.objects.filter(status='active').select_related('company').prefetch_related('tags')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['type', 'experience_level', 'is_remote', 'status', 'company__slug']
    search_fields = ['title', 'description', 'company__name', 'location']
    ordering_fields = ['posted_at', 'salary_min', 'application_deadline']
    ordering = ['-posted_at']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return JobCreateSerializer
        return JobListSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsCompanyOrReadOnly()]
        return [permissions.AllowAny()]

    def perform_create(self, serializer):
        serializer.save(posted_by_user_id=self.request.user.id)


class JobDetailView(generics.RetrieveAPIView):
    """Get job details and increment view count."""
    queryset = Job.objects.select_related('company').prefetch_related('tags')
    serializer_class = JobDetailSerializer
    permission_classes = [permissions.AllowAny]

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.views_count += 1
        instance.save(update_fields=['views_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)


class MyJobsView(generics.ListAPIView):
    """List jobs posted by the current company user."""
    serializer_class = JobListSerializer

    def get_queryset(self):
        return Job.objects.filter(
            posted_by_user_id=self.request.user.id
        ).select_related('company').prefetch_related('tags')


class JobUpdateView(generics.RetrieveUpdateDestroyAPIView):
    """Update or delete a job (company only, own jobs)."""
    serializer_class = JobDetailSerializer
    permission_classes = [IsCompanyOrReadOnly]

    def get_queryset(self):
        return Job.objects.filter(
            posted_by_user_id=self.request.user.id
        ).select_related('company').prefetch_related('tags')


class RecommendedJobsView(APIView):
    """Get ML-powered job recommendations for the current user."""
    
    def get(self, request):
        try:
            ml_url = f"{settings.ML_SERVICE_URL}/api/ml/recommend/"
            response = requests.post(
                ml_url,
                json={
                    'user_id': request.user.id,
                },
                timeout=10
            )
            if response.status_code == 200:
                recommended_ids = response.json().get('job_ids', [])
                jobs = Job.objects.filter(id__in=recommended_ids, status='active')
                serializer = JobListSerializer(jobs, many=True)
                return Response(serializer.data)
        except requests.RequestException:
            pass
        
        # Fallback: return latest jobs
        jobs = Job.objects.filter(status='active').order_by('-posted_at')[:20]
        serializer = JobListSerializer(jobs, many=True)
        return Response(serializer.data)


class CompanyListView(generics.ListAPIView):
    """List companies."""
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'industry']


class CompanyDetailView(generics.RetrieveAPIView):
    """Get company details."""
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'slug'


class TagListView(generics.ListAPIView):
    """List all tags."""
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [permissions.AllowAny]
