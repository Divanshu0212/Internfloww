from django.db import models


class InterviewReport(models.Model):
    """Structured interview experience report."""
    
    DIFFICULTY_CHOICES = [(i, str(i)) for i in range(1, 11)]
    RESULT_CHOICES = [
        ('offer', 'Received Offer'),
        ('rejected', 'Rejected'),
        ('ghosted', 'Ghosted'),
        ('pending', 'Pending'),
        ('withdrawn', 'Withdrawn'),
    ]
    
    user_id = models.IntegerField()
    company_name = models.CharField(max_length=200)
    company_slug = models.SlugField(max_length=200)
    role_title = models.CharField(max_length=300)
    is_anonymous = models.BooleanField(default=True)
    application_source = models.CharField(max_length=100, blank=True)  # LinkedIn, referral, career fair
    interview_date = models.DateField()
    total_rounds = models.IntegerField(default=1)
    overall_difficulty = models.IntegerField(choices=DIFFICULTY_CHOICES, default=5)
    result = models.CharField(max_length=20, choices=RESULT_CHOICES, default='pending')
    experience_text = models.TextField()
    questions = models.JSONField(default=list)  # List of {question, topic, difficulty}
    tips = models.TextField(blank=True)
    would_recommend = models.BooleanField(default=True)
    interviewer_rating = models.IntegerField(null=True, blank=True)  # 1-5
    upvotes = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'interview_reports'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.role_title} at {self.company_name}"


class OfferReport(models.Model):
    """Anonymous salary/offer report."""
    
    user_id = models.IntegerField()
    company_name = models.CharField(max_length=200)
    company_slug = models.SlugField(max_length=200)
    role_title = models.CharField(max_length=300)
    location = models.CharField(max_length=200)
    offer_date = models.DateField()
    base_salary = models.DecimalField(max_digits=10, decimal_places=2)
    salary_currency = models.CharField(max_length=3, default='USD')
    salary_period = models.CharField(max_length=20, default='monthly')
    signing_bonus = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    housing_stipend = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    relocation = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    other_benefits = models.TextField(blank=True)
    total_compensation = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    education_level = models.CharField(max_length=50, blank=True)
    years_experience = models.IntegerField(default=0)
    return_offer = models.BooleanField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'offer_reports'
        ordering = ['-created_at']

    def __str__(self):
        return f"Offer: {self.role_title} at {self.company_name}"


class CompanyRating(models.Model):
    """Company rating and review by user."""
    
    user_id = models.IntegerField()
    company_name = models.CharField(max_length=200)
    company_slug = models.SlugField(max_length=200)
    overall_rating = models.IntegerField(default=3)  # 1-5
    culture_rating = models.IntegerField(default=3)
    work_life_balance = models.IntegerField(default=3)
    mentorship_rating = models.IntegerField(default=3)
    learning_opportunities = models.IntegerField(default=3)
    diversity_inclusion = models.IntegerField(default=3)
    response_quality = models.IntegerField(default=3)  # ghosting index
    review_text = models.TextField(blank=True)
    is_anonymous = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'company_ratings'
        ordering = ['-created_at']
