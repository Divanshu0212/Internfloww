from django.db import models


class Registration(models.Model):
    """Hackathon participant registration."""
    
    STATUS_CHOICES = [
        ('registered', 'Registered'),
        ('confirmed', 'Confirmed'),
        ('waitlisted', 'Waitlisted'),
        ('cancelled', 'Cancelled'),
        ('checked_in', 'Checked In'),
    ]
    
    hackathon_id = models.IntegerField(db_index=True)
    user_id = models.IntegerField(db_index=True)
    team_id = models.IntegerField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='registered')
    dietary_restrictions = models.CharField(max_length=200, blank=True)
    t_shirt_size = models.CharField(max_length=5, blank=True)
    emergency_contact = models.CharField(max_length=200, blank=True)
    skills = models.JSONField(default=list)
    interests = models.JSONField(default=list)
    experience_level = models.CharField(max_length=20, blank=True)
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'registrations'
        unique_together = ('hackathon_id', 'user_id')
        ordering = ['-registered_at']

    def __str__(self):
        return f"User {self.user_id} - Hackathon {self.hackathon_id} ({self.status})"
