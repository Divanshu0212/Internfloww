from rest_framework import serializers
from .models import Connection, OutreachLog


class ConnectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Connection
        fields = '__all__'
        read_only_fields = ('id', 'strength_score', 'created_at', 'updated_at')


class OutreachLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = OutreachLog
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'updated_at')
