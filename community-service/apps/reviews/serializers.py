from rest_framework import serializers
from .models import InterviewReport, OfferReport, CompanyRating


class InterviewReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = InterviewReport
        fields = '__all__'
        read_only_fields = ('id', 'upvotes', 'created_at')


class OfferReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = OfferReport
        fields = '__all__'
        read_only_fields = ('id', 'created_at')


class CompanyRatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompanyRating
        fields = '__all__'
        read_only_fields = ('id', 'created_at')


class CompanyAnalyticsSerializer(serializers.Serializer):
    company_slug = serializers.CharField()
    avg_rating = serializers.FloatField()
    avg_difficulty = serializers.FloatField()
    total_reports = serializers.IntegerField()
    offer_rate = serializers.FloatField()
    avg_salary = serializers.FloatField(allow_null=True)
    ghosting_rate = serializers.FloatField()
