import io
import uuid
from datetime import timedelta
from django.conf import settings

minio_client = settings.MINIO_CLIENT
bucket = settings.MINIO_BUCKET_NAME


def upload_document(file_obj, filename: str, content_type: str = "application/octet-stream") -> str:
    """Upload a file to MinIO and return its object name (key)."""
    if minio_client is None:
        raise RuntimeError("MinIO client is not configured")
    object_name = f"documents/{uuid.uuid4()}/{filename}"
    data = file_obj.read()
    minio_client.put_object(
        bucket,
        object_name,
        io.BytesIO(data),
        length=len(data),
        content_type=content_type,
    )
    return object_name


def get_presigned_url(object_name: str, expires_seconds: int = 3600) -> str:
    """Generate a time-limited presigned download URL for a document."""
    if minio_client is None:
        return ""
    return minio_client.presigned_get_object(
        bucket,
        object_name,
        expires=timedelta(seconds=expires_seconds),
    )


def delete_document(object_name: str) -> None:
    """Delete a document from MinIO."""
    if minio_client is None:
        return
    minio_client.remove_object(bucket, object_name)
