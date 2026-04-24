from django.db import models


class Company(models.Model):
    """Company profile for job listings."""
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    logo_url = models.URLField(blank=True)
    website = models.URLField(blank=True)
    description = models.TextField(blank=True)
    industry = models.CharField(max_length=100, blank=True)
    size = models.CharField(max_length=50, blank=True)  # e.g., "1-50", "51-200", "201-500"
    headquarters = models.CharField(max_length=200, blank=True)
    founded_year = models.IntegerField(null=True, blank=True)
    glassdoor_rating = models.FloatField(null=True, blank=True)
    response_rate = models.FloatField(null=True, blank=True)
    return_offer_rate = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'companies'
        verbose_name_plural = 'companies'
        ordering = ['name']

    def __str__(self):
        return self.name


class Tag(models.Model):
    """Skill/technology tags for job filtering."""
    
    name = models.CharField(max_length=50, unique=True)
    
    class Meta:
        db_table = 'tags'
    
    def __str__(self):
        return self.name


class Job(models.Model):
    """Job/internship listing."""
    
    TYPE_CHOICES = [
        ('internship', 'Internship'),
        ('full_time', 'Full-Time'),
        ('part_time', 'Part-Time'),
        ('co_op', 'Co-Op'),
        ('contract', 'Contract'),
    ]
    
    EXPERIENCE_CHOICES = [
        ('entry', 'Entry Level'),
        ('mid', 'Mid Level'),
        ('senior', 'Senior Level'),
    ]
    
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('expired', 'Expired'),
        ('filled', 'Filled'),
        ('draft', 'Draft'),
    ]
    
    title = models.CharField(max_length=300)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='jobs')
    posted_by_user_id = models.IntegerField(null=True, blank=True, help_text="User ID of the company user who posted this job")
    description = models.TextField()
    requirements = models.TextField(blank=True)
    responsibilities = models.TextField(blank=True)
    benefits = models.TextField(blank=True, help_text="Job benefits/perks")
    qualifications = models.JSONField(default=list, blank=True, help_text="List of qualification bullet points")
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='internship')
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES, default='entry')
    location = models.CharField(max_length=200)
    is_remote = models.BooleanField(default=False)
    salary_min = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    salary_max = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    salary_currency = models.CharField(max_length=3, default='USD')
    salary_period = models.CharField(max_length=20, default='monthly')  # hourly, monthly, yearly
    tags = models.ManyToManyField(Tag, related_name='jobs', blank=True)
    application_url = models.URLField(blank=True, help_text="External link to apply")
    application_email = models.EmailField(blank=True, help_text="Email to send applications to")
    application_deadline = models.DateTimeField(null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    duration = models.CharField(max_length=100, blank=True)  # e.g., "3 months", "6 months"
    openings_count = models.IntegerField(default=1, help_text="Number of available positions")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    views_count = models.IntegerField(default=0)
    applications_count = models.IntegerField(default=0)
    source = models.CharField(max_length=100, blank=True)  # Where the job was scraped from
    external_id = models.CharField(max_length=255, blank=True)
    posted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'jobs'
        ordering = ['-posted_at']
        indexes = [
            models.Index(fields=['status', '-posted_at']),
            models.Index(fields=['company', 'status']),
            models.Index(fields=['type', 'status']),
            models.Index(fields=['posted_by_user_id']),
        ]

    def __str__(self):
        return f"{self.title} at {self.company.name}"
