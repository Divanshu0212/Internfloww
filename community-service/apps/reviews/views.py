from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import Avg, Count, Q
from .models import InterviewReport, OfferReport, CompanyRating
from .serializers import (
    InterviewReportSerializer, OfferReportSerializer,
    CompanyRatingSerializer
)


class InterviewReportListCreateView(generics.ListCreateAPIView):
    serializer_class = InterviewReportSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        queryset = InterviewReport.objects.all()
        company = self.request.query_params.get('company')
        if company:
            queryset = queryset.filter(company_slug=company)
        return queryset

    def perform_create(self, serializer):
        serializer.save(user_id=self.request.user.id)


class OfferReportListCreateView(generics.ListCreateAPIView):
    serializer_class = OfferReportSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        queryset = OfferReport.objects.all()
        company = self.request.query_params.get('company')
        if company:
            queryset = queryset.filter(company_slug=company)
        return queryset

    def perform_create(self, serializer):
        serializer.save(user_id=self.request.user.id)


class CompanyRatingView(generics.ListCreateAPIView):
    serializer_class = CompanyRatingSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        queryset = CompanyRating.objects.all()
        company = self.request.query_params.get('company')
        if company:
            queryset = queryset.filter(company_slug=company)
        return queryset

    def perform_create(self, serializer):
        serializer.save(user_id=self.request.user.id)


class CompanyAnalyticsView(APIView):
    """Get aggregated analytics for a company."""
    permission_classes = [permissions.AllowAny]

    def get(self, request, company_slug):
        reports = InterviewReport.objects.filter(company_slug=company_slug)
        offers = OfferReport.objects.filter(company_slug=company_slug)
        ratings = CompanyRating.objects.filter(company_slug=company_slug)

        total = reports.count()
        offer_count = reports.filter(result='offer').count()
        ghosted_count = reports.filter(result='ghosted').count()

        return Response({
            'company_slug': company_slug,
            'avg_rating': ratings.aggregate(avg=Avg('overall_rating'))['avg'] or 0,
            'avg_difficulty': reports.aggregate(avg=Avg('overall_difficulty'))['avg'] or 0,
            'total_reports': total,
            'offer_rate': (offer_count / total * 100) if total > 0 else 0,
            'avg_salary': offers.aggregate(avg=Avg('base_salary'))['avg'],
            'ghosting_rate': (ghosted_count / total * 100) if total > 0 else 0,
        })
