from rest_framework import status as http_status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from .models import Document
from .serializers import DocumentSerializer, DocumentUploadSerializer
from .storage import upload_document, delete_document


class DocumentListView(APIView):
    """List documents for an application."""
    
    def get(self, request, application_id):
        docs = Document.objects.filter(
            application_id=application_id,
            user_id=request.user.id
        )
        serializer = DocumentSerializer(docs, many=True)
        return Response(serializer.data)


class DocumentUploadView(APIView):
    """Upload a document to an application."""
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request, application_id):
        serializer = DocumentUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        file_obj = serializer.validated_data['file']
        doc_type = serializer.validated_data['type']
        
        try:
            object_name = upload_document(
                file_obj, file_obj.name, file_obj.content_type
            )
        except RuntimeError as e:
            return Response(
                {'error': str(e)},
                status=http_status.HTTP_503_SERVICE_UNAVAILABLE
            )
        
        doc = Document.objects.create(
            application_id=application_id,
            user_id=request.user.id,
            name=file_obj.name,
            type=doc_type,
            object_name=object_name,
            content_type=file_obj.content_type,
            size_bytes=file_obj.size,
        )
        
        return Response(
            DocumentSerializer(doc).data,
            status=http_status.HTTP_201_CREATED
        )


class DocumentDeleteView(APIView):
    """Delete a document."""
    
    def delete(self, request, pk):
        try:
            doc = Document.objects.get(pk=pk, user_id=request.user.id)
        except Document.DoesNotExist:
            return Response(status=http_status.HTTP_404_NOT_FOUND)
        
        delete_document(doc.object_name)
        doc.delete()
        return Response(status=http_status.HTTP_204_NO_CONTENT)
