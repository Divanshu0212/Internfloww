from django.db import models


class Document(models.Model):
    """Document attached to an application (resume, cover letter, portfolio)."""
    
    TYPE_CHOICES = [
        ('resume', 'Resume'),
        ('cover_letter', 'Cover Letter'),
        ('portfolio', 'Portfolio'),
        ('other', 'Other'),
    ]
    
    application_id = models.IntegerField(db_index=True)
    user_id = models.IntegerField(db_index=True)
    name = models.CharField(max_length=255)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='other')
    object_name = models.CharField(max_length=500)  # MinIO object key
    content_type = models.CharField(max_length=100, default='application/octet-stream')
    size_bytes = models.BigIntegerField(default=0)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'documents'
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.name} ({self.type})"
