from rest_framework import serializers
from .models import Application, StageHistory


class StageHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = StageHistory
        fields = ('id', 'from_stage', 'to_stage', 'changed_at', 'notes')


class ApplicationSerializer(serializers.ModelSerializer):
    stage_history = StageHistorySerializer(many=True, read_only=True)

    class Meta:
        model = Application
        fields = ('id', 'job_id', 'company_name', 'role_title', 'stage',
                  'priority', 'application_url', 'portal_url', 'salary_offered',
                  'location', 'is_remote', 'applied_date', 'deadline',
                  'referral_contact', 'recruiter_name', 'recruiter_email',
                  'role_id', 'notes', 'custom_fields', 'stage_history',
                  'created_at', 'updated_at')
        read_only_fields = ('id', 'created_at', 'updated_at')


class StageUpdateSerializer(serializers.Serializer):
    stage = serializers.ChoiceField(choices=Application.STAGE_CHOICES)
    notes = serializers.CharField(required=False, default='')


class ApplicationStatsSerializer(serializers.Serializer):
    total = serializers.IntegerField()
    by_stage = serializers.DictField()
    response_rate = serializers.FloatField()
    avg_days_to_response = serializers.FloatField(allow_null=True)
