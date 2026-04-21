from django.db import models


class Application(models.Model):
    """Kanban application tracker."""
    
    STAGE_CHOICES = [
        ('wishlist', 'Wishlist'),
        ('applied', 'Applied'),
        ('screening', 'Screening'),
        ('technical', 'Technical Interview'),
        ('final', 'Final Round'),
        ('offer', 'Offer'),
        ('rejected', 'Rejected'),
        ('withdrawn', 'Withdrawn'),
    ]
    
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    user_id = models.IntegerField(db_index=True)
    job_id = models.IntegerField(null=True, blank=True)  # FK to job-service
    company_name = models.CharField(max_length=200)
    role_title = models.CharField(max_length=300)
    stage = models.CharField(max_length=20, choices=STAGE_CHOICES, default='wishlist')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
    application_url = models.URLField(blank=True)
    portal_url = models.URLField(blank=True)
    salary_offered = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    location = models.CharField(max_length=200, blank=True)
    is_remote = models.BooleanField(default=False)
    applied_date = models.DateField(null=True, blank=True)
    deadline = models.DateField(null=True, blank=True)
    referral_contact = models.CharField(max_length=200, blank=True)
    recruiter_name = models.CharField(max_length=200, blank=True)
    recruiter_email = models.EmailField(blank=True)
    role_id = models.CharField(max_length=100, blank=True)  # Company's role ID
    notes = models.TextField(blank=True)
    custom_fields = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'applications'
        ordering = ['-updated_at']
        indexes = [
            models.Index(fields=['user_id', 'stage']),
            models.Index(fields=['user_id', '-updated_at']),
        ]

    def __str__(self):
        return f"{self.role_title} at {self.company_name} ({self.stage})"


class StageHistory(models.Model):
    """Track stage transitions."""
    
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='stage_history')
    from_stage = models.CharField(max_length=20)
    to_stage = models.CharField(max_length=20)
    changed_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)

    class Meta:
        db_table = 'stage_history'
        ordering = ['-changed_at']
