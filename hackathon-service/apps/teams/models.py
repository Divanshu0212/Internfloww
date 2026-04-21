from django.db import models


class Team(models.Model):
    """Hackathon team."""
    
    hackathon_id = models.IntegerField(db_index=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    leader_user_id = models.IntegerField()
    looking_for_members = models.BooleanField(default=True)
    required_skills = models.JSONField(default=list)
    max_size = models.IntegerField(default=4)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'teams'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class TeamMember(models.Model):
    """Team membership."""
    
    ROLE_CHOICES = [
        ('leader', 'Leader'),
        ('member', 'Member'),
    ]
    
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='members')
    user_id = models.IntegerField()
    username = models.CharField(max_length=150, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='member')
    skills = models.JSONField(default=list)
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'team_members'
        unique_together = ('team', 'user_id')

    def __str__(self):
        return f"{self.username} in {self.team.name}"


class TeamInvite(models.Model):
    """Team invitation."""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('declined', 'Declined'),
    ]
    
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='invites')
    from_user_id = models.IntegerField()
    to_user_id = models.IntegerField()
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'team_invites'
        unique_together = ('team', 'to_user_id')
