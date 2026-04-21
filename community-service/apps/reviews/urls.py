from django.urls import path
from . import views

urlpatterns = [
    path('interview/', views.InterviewReportListCreateView.as_view(), name='interview-reports'),
    path('offers/', views.OfferReportListCreateView.as_view(), name='offer-reports'),
    path('ratings/', views.CompanyRatingView.as_view(), name='company-ratings'),
    path('analytics/<slug:company_slug>/', views.CompanyAnalyticsView.as_view(), name='company-analytics'),
]
