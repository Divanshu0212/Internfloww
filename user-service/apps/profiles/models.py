from django.db import models
from django.conf import settings


class Skill(models.Model):
    """Standardised skill taxonomy."""
    
    PROFICIENCY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('expert', 'Expert'),
    ]
    
    name = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=100, blank=True)  # e.g., "Programming", "Data Science"
    
    class Meta:
        db_table = 'skills'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Profile(models.Model):
    """Extended user profile with career data."""
    
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile'
    )
    headline = models.CharField(max_length=200, blank=True)
    professional_summary = models.TextField(blank=True, help_text="Brief professional summary or objective")
    major = models.CharField(max_length=200, blank=True)
    gpa = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    resume_url = models.URLField(blank=True)
    resume_file = models.FileField(upload_to='resumes/', blank=True, null=True)
    portfolio_url = models.URLField(blank=True)
    website_url = models.URLField(blank=True)
    preferred_locations = models.JSONField(default=list, blank=True)
    preferred_roles = models.JSONField(default=list, blank=True)
    open_to_remote = models.BooleanField(default=True)
    certifications = models.JSONField(default=list, blank=True, help_text="List of certification strings")
    languages = models.JSONField(default=list, blank=True, help_text="Spoken languages")
    interests = models.JSONField(default=list, blank=True, help_text="Professional interests/tags")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'profiles'

    def __str__(self):
        return f"Profile: {self.user.email}"


class UserSkill(models.Model):
    """Many-to-many relationship between users and skills with proficiency."""
    
    PROFICIENCY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('expert', 'Expert'),
    ]
    
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='user_skills')
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='user_skills')
    proficiency = models.CharField(max_length=20, choices=PROFICIENCY_CHOICES, default='intermediate')
    years_experience = models.FloatField(default=0)
    
    class Meta:
        db_table = 'user_skills'
        unique_together = ('profile', 'skill')

    def __str__(self):
        return f"{self.profile.user.email} - {self.skill.name} ({self.proficiency})"


class Experience(models.Model):
    """Work/internship experience entries."""
    
    TYPE_CHOICES = [
        ('internship', 'Internship'),
        ('full_time', 'Full-Time'),
        ('part_time', 'Part-Time'),
        ('freelance', 'Freelance'),
        ('project', 'Project'),
    ]
    
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='experiences')
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='internship')
    location = models.CharField(max_length=200, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    is_current = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    bullet_points = models.JSONField(default=list, blank=True, help_text="List of bullet-point descriptions")
    technologies = models.JSONField(default=list, blank=True)

    class Meta:
        db_table = 'experiences'
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.title} at {self.company}"


class Education(models.Model):
    """Education entries."""
    
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='education')
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=200)
    field_of_study = models.CharField(max_length=200, blank=True)
    start_year = models.IntegerField()
    end_year = models.IntegerField(null=True, blank=True)
    gpa = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    activities = models.TextField(blank=True)

    class Meta:
        db_table = 'education'
        ordering = ['-start_year']

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Project(models.Model):
    """User's projects with bullet-point descriptions."""
    
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=300)
    description = models.TextField(blank=True)
    bullet_points = models.JSONField(default=list, blank=True, help_text="List of bullet-point descriptions")
    technologies = models.JSONField(default=list, blank=True)
    project_url = models.URLField(blank=True, help_text="Live project URL")
    github_url = models.URLField(blank=True, help_text="GitHub repository URL")
    thumbnail_url = models.URLField(blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'projects'
        ordering = ['-created_at']

    def __str__(self):
        return self.title
