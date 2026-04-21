from rest_framework import serializers
from .models import JournalEntry


class JournalEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = JournalEntry
        fields = ('id', 'application_id', 'round_type', 'round_number',
                  'interviewer_name', 'date', 'duration_minutes', 'questions',
                  'notes', 'sentiment', 'difficulty', 'follow_up_needed',
                  'created_at', 'updated_at')
        read_only_fields = ('id', 'created_at', 'updated_at')
