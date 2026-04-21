from rest_framework import status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from apps.listings.models import Job
from apps.listings.serializers import JobListSerializer


class FullTextSearchView(APIView):
    """Full-text search across job listings using PostgreSQL full-text search."""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        query = request.query_params.get('q', '')
        if not query:
            return Response({'results': [], 'count': 0})

        # Use PostgreSQL full-text search as fallback when ES is not available
        from django.contrib.postgres.search import SearchVector, SearchQuery, SearchRank
        
        try:
            search_vector = SearchVector('title', weight='A') + \
                           SearchVector('description', weight='B') + \
                           SearchVector('company__name', weight='A')
            search_query = SearchQuery(query)
            
            jobs = Job.objects.annotate(
                rank=SearchRank(search_vector, search_query)
            ).filter(
                rank__gte=0.1,
                status='active'
            ).order_by('-rank')[:50]
        except Exception:
            # Simple fallback
            jobs = Job.objects.filter(
                status='active'
            ).filter(
                models.Q(title__icontains=query) |
                models.Q(description__icontains=query) |
                models.Q(company__name__icontains=query)
            )[:50]

        serializer = JobListSerializer(jobs, many=True)
        return Response({
            'results': serializer.data,
            'count': len(serializer.data),
            'query': query
        })
