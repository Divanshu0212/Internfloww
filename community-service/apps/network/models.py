from django.db import models


class Connection(models.Model):
    """Professional connection between users."""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('declined', 'Declined'),
    ]
    
    from_user_id = models.IntegerField()
    to_user_id = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    message = models.TextField(blank=True)
    strength_score = models.FloatField(default=0)  # Calculated connection strength
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'connections'
        unique_together = ('from_user_id', 'to_user_id')

    def __str__(self):
        return f"Connection: {self.from_user_id} -> {self.to_user_id}"


class OutreachLog(models.Model):
    """Track outreach attempts to potential connections/referrals."""
    
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('sent', 'Sent'),
        ('responded', 'Responded'),
        ('referred', 'Referral Given'),
        ('no_response', 'No Response'),
    ]
    
    user_id = models.IntegerField()
    contact_name = models.CharField(max_length=200)
    contact_company = models.CharField(max_length=200, blank=True)
    contact_title = models.CharField(max_length=200, blank=True)
    contact_linkedin = models.URLField(blank=True)
    contact_email = models.EmailField(blank=True)
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    sent_date = models.DateField(null=True, blank=True)
    response_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'outreach_logs'
        ordering = ['-updated_at']

    def __str__(self):
        return f"Outreach to {self.contact_name} ({self.status})"
