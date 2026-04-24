from django.db import models


class Hackathon(models.Model):
    """Hackathon event listing."""
    
    FORMAT_CHOICES = [
        ('in_person', 'In-Person'),
        ('virtual', 'Virtual'),
        ('hybrid', 'Hybrid'),
    ]
    
    STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('ongoing', 'Ongoing'),
        ('judging', 'Judging'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    SOURCE_CHOICES = [
        ('internal', 'InternFlow Hosted'),
        ('mlh', 'MLH'),
        ('devpost', 'Devpost'),
        ('external', 'External'),
    ]
    
    ELIGIBILITY_CHOICES = [
        ('open', 'Open to All'),
        ('students', 'Students Only'),
        ('professionals', 'Professionals Only'),
        ('invite', 'Invite Only'),
    ]
    
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True)
    description = models.TextField()
    short_description = models.CharField(max_length=500, blank=True)
    organizer_name = models.CharField(max_length=200)
    organizer_user_id = models.IntegerField(null=True, blank=True)
    website_url = models.URLField(blank=True, help_text="External hackathon site link to redirect users")
    registration_url = models.URLField(blank=True, help_text="Direct registration link")
    logo_url = models.URLField(blank=True)
    banner_url = models.URLField(blank=True)
    format = models.CharField(max_length=20, choices=FORMAT_CHOICES, default='virtual')
    location = models.CharField(max_length=300, blank=True)
    timezone = models.CharField(max_length=50, default='UTC')
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    registration_deadline = models.DateTimeField(null=True, blank=True)
    max_participants = models.IntegerField(null=True, blank=True)
    max_team_size = models.IntegerField(default=4)
    min_team_size = models.IntegerField(default=1)
    eligibility = models.CharField(max_length=20, choices=ELIGIBILITY_CHOICES, default='open')
    rules = models.TextField(blank=True, help_text="Hackathon rules and guidelines")
    judging_criteria = models.JSONField(default=list, blank=True, help_text="List of judging criteria")
    sponsors = models.JSONField(default=list, blank=True, help_text="List of sponsor names/objects")
    contact_email = models.EmailField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming')
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, default='internal')
    external_id = models.CharField(max_length=255, blank=True)
    prize_pool = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    prize_currency = models.CharField(max_length=3, default='USD')
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'hackathons'
        ordering = ['-start_date']
        indexes = [
            models.Index(fields=['status', '-start_date']),
            models.Index(fields=['source', 'status']),
            models.Index(fields=['organizer_user_id']),
        ]

    def __str__(self):
        return self.title


class Track(models.Model):
    """Hackathon tracks/categories."""
    
    hackathon = models.ForeignKey(Hackathon, on_delete=models.CASCADE, related_name='tracks')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    prize_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    class Meta:
        db_table = 'tracks'

    def __str__(self):
        return f"{self.name} - {self.hackathon.title}"


class Prize(models.Model):
    """Hackathon prizes."""
    
    hackathon = models.ForeignKey(Hackathon, on_delete=models.CASCADE, related_name='prizes')
    track = models.ForeignKey(Track, on_delete=models.CASCADE, null=True, blank=True, related_name='prizes')
    name = models.CharField(max_length=200)  # e.g., "1st Place", "Best AI Project"
    description = models.TextField(blank=True)
    value = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    rank = models.IntegerField(default=1)

    class Meta:
        db_table = 'prizes'
        ordering = ['rank']

    def __str__(self):
        return f"{self.name} - {self.hackathon.title}"


class HackathonTag(models.Model):
    """Technology/domain tags for hackathons."""
    
    name = models.CharField(max_length=50, unique=True)
    
    class Meta:
        db_table = 'hackathon_tags'
    
    def __str__(self):
        return self.name


class HackathonTagRelation(models.Model):
    hackathon = models.ForeignKey(Hackathon, on_delete=models.CASCADE, related_name='tag_relations')
    tag = models.ForeignKey(HackathonTag, on_delete=models.CASCADE, related_name='hackathon_relations')

    class Meta:
        db_table = 'hackathon_tag_relations'
        unique_together = ('hackathon', 'tag')
