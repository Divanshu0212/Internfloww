from rest_framework import serializers
from .models import JobAlert


class JobAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobAlert
        fields = ('id', 'keywords', 'job_types', 'locations', 'remote_only',
                  'min_salary', 'company_ids', 'frequency', 'is_active',
                  'last_sent_at', 'created_at')
        read_only_fields = ('id', 'last_sent_at', 'created_at')
