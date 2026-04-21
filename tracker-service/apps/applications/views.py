from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import Count
from .models import Application, StageHistory
from .serializers import (
    ApplicationSerializer, StageUpdateSerializer, ApplicationStatsSerializer
)


class ApplicationListCreateView(generics.ListCreateAPIView):
    """List all applications for the current user, or create a new one."""
    serializer_class = ApplicationSerializer

    def get_queryset(self):
        queryset = Application.objects.filter(user_id=self.request.user.id)
        stage = self.request.query_params.get('stage')
        if stage:
            queryset = queryset.filter(stage=stage)
        return queryset.prefetch_related('stage_history')

    def perform_create(self, serializer):
        serializer.save(user_id=self.request.user.id)


class ApplicationDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Get, update, or delete an application."""
    serializer_class = ApplicationSerializer

    def get_queryset(self):
        return Application.objects.filter(user_id=self.request.user.id)


class ApplicationStageUpdateView(APIView):
    """Move an application to a new Kanban stage."""

    def patch(self, request, pk):
        try:
            app = Application.objects.get(pk=pk, user_id=request.user.id)
        except Application.DoesNotExist:
            return Response({'error': 'Application not found'}, status=status.HTTP_404_NOT_FOUND)

        serializer = StageUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        old_stage = app.stage
        new_stage = serializer.validated_data['stage']

        # Record stage transition
        StageHistory.objects.create(
            application=app,
            from_stage=old_stage,
            to_stage=new_stage,
            notes=serializer.validated_data.get('notes', '')
        )

        app.stage = new_stage
        app.save()

        return Response(ApplicationSerializer(app).data)


class ApplicationStatsView(APIView):
    """Get funnel conversion stats for the current user."""

    def get(self, request):
        apps = Application.objects.filter(user_id=request.user.id)
        total = apps.count()
        by_stage = dict(apps.values_list('stage').annotate(count=Count('id')).values_list('stage', 'count'))
        
        # Calculate response rate
        applied = apps.exclude(stage='wishlist').count()
        responded = apps.filter(stage__in=['screening', 'technical', 'final', 'offer', 'rejected']).count()
        response_rate = (responded / applied * 100) if applied > 0 else 0

        return Response({
            'total': total,
            'by_stage': by_stage,
            'response_rate': round(response_rate, 1),
            'avg_days_to_response': None,  # Calculated from stage history in production
        })
