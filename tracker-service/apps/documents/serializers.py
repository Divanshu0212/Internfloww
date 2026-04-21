from rest_framework import serializers
from .models import Document


class DocumentSerializer(serializers.ModelSerializer):
    download_url = serializers.SerializerMethodField()

    class Meta:
        model = Document
        fields = ('id', 'application_id', 'name', 'type', 'content_type',
                  'size_bytes', 'download_url', 'uploaded_at')

    def get_download_url(self, obj):
        from .storage import get_presigned_url
        return get_presigned_url(obj.object_name)


class DocumentUploadSerializer(serializers.Serializer):
    file = serializers.FileField()
    type = serializers.ChoiceField(choices=Document.TYPE_CHOICES, default='other')
