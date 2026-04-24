from rest_framework import generics, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Hackathon
from .serializers import (
    HackathonListSerializer, HackathonDetailSerializer, HackathonCreateSerializer
)
from config.permissions import IsCompanyOrReadOnly


class HackathonListCreateView(generics.ListCreateAPIView):
    """List hackathons with filtering, or create a new one (company only)."""
    queryset = Hackathon.objects.prefetch_related('tracks', 'prizes', 'tag_relations__tag')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['format', 'status', 'source', 'is_featured', 'eligibility']
    search_fields = ['title', 'description', 'organizer_name', 'location']
    ordering_fields = ['start_date', 'prize_pool', 'created_at']
    ordering = ['-start_date']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return HackathonCreateSerializer
        return HackathonListSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsCompanyOrReadOnly()]
        return [permissions.AllowAny()]

    def perform_create(self, serializer):
        serializer.save(organizer_user_id=self.request.user.id)


class HackathonDetailView(generics.RetrieveUpdateAPIView):
    """Get or update hackathon details."""
    queryset = Hackathon.objects.prefetch_related('tracks', 'prizes', 'tag_relations__tag')
    serializer_class = HackathonDetailSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'slug'


class MyHackathonsView(generics.ListAPIView):
    """List hackathons posted by the current company user."""
    serializer_class = HackathonListSerializer

    def get_queryset(self):
        return Hackathon.objects.filter(
            organizer_user_id=self.request.user.id
        ).prefetch_related('tracks', 'prizes', 'tag_relations__tag')
