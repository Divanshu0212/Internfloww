from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user model for InternFlow."""
    
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('company', 'Company'),
        ('recruiter', 'Recruiter'),
        ('admin', 'Admin'),
    ]
    
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    university = models.CharField(max_length=200, blank=True)
    graduation_year = models.IntegerField(null=True, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    bio = models.TextField(max_length=500, blank=True)
    linkedin_url = models.URLField(blank=True)
    github_username = models.CharField(max_length=100, blank=True)
    portfolio_url = models.URLField(blank=True)
    is_verified = models.BooleanField(default=False)

    # Company-specific fields
    company_name = models.CharField(max_length=300, blank=True)
    company_website = models.URLField(blank=True)
    company_description = models.TextField(blank=True)
    company_industry = models.CharField(max_length=200, blank=True)
    company_size = models.CharField(max_length=50, blank=True)  # e.g., "1-50", "51-200"
    company_logo_url = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    class Meta:
        db_table = 'users'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.email} ({self.role})"

    @property
    def is_company(self):
        return self.role == 'company'

    @property
    def is_student(self):
        return self.role == 'student'


class SocialProfile(models.Model):
    """Linked social/OAuth accounts."""
    
    PROVIDER_CHOICES = [
        ('linkedin', 'LinkedIn'),
        ('github', 'GitHub'),
        ('google', 'Google'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='social_profiles')
    provider = models.CharField(max_length=20, choices=PROVIDER_CHOICES)
    provider_id = models.CharField(max_length=255)
    access_token = models.TextField(blank=True)
    refresh_token = models.TextField(blank=True)
    extra_data = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'social_profiles'
        unique_together = ('user', 'provider')

    def __str__(self):
        return f"{self.user.email} - {self.provider}"
