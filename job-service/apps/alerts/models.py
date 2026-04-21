from django.db import models


class JobAlert(models.Model):
    """User-defined alert preferences for job notifications."""
    
    FREQUENCY_CHOICES = [
        ('daily', 'Daily Digest'),
        ('weekly', 'Weekly Digest'),
        ('instant', 'Instant Notification'),
    ]
    
    user_id = models.IntegerField()  # Foreign key to user-service
    keywords = models.JSONField(default=list)
    job_types = models.JSONField(default=list)  # internship, full_time, etc.
    locations = models.JSONField(default=list)
    remote_only = models.BooleanField(default=False)
    min_salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    company_ids = models.JSONField(default=list)
    frequency = models.CharField(max_length=20, choices=FREQUENCY_CHOICES, default='daily')
    is_active = models.BooleanField(default=True)
    last_sent_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'job_alerts'

    def __str__(self):
        return f"Alert for user {self.user_id}: {', '.join(self.keywords)}"
