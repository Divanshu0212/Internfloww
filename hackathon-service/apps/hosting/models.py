from django.db import models


class JudgingRubric(models.Model):
    """Rubric criteria for judging submissions."""
    
    hackathon_id = models.IntegerField(db_index=True)
    name = models.CharField(max_length=200)  # e.g., "Innovation", "Technical Complexity"
    description = models.TextField(blank=True)
    max_score = models.IntegerField(default=10)
    weight = models.FloatField(default=1.0)
    order = models.IntegerField(default=0)

    class Meta:
        db_table = 'judging_rubrics'
        ordering = ['order']

    def __str__(self):
        return self.name


class Submission(models.Model):
    """Hackathon project submission."""
    
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('judged', 'Judged'),
    ]
    
    hackathon_id = models.IntegerField(db_index=True)
    team_id = models.IntegerField(null=True, blank=True)
    user_id = models.IntegerField()
    title = models.CharField(max_length=300)
    description = models.TextField()
    github_url = models.URLField(blank=True)
    demo_url = models.URLField(blank=True)
    video_url = models.URLField(blank=True)
    presentation_url = models.URLField(blank=True)
    track_id = models.IntegerField(null=True, blank=True)
    technologies = models.JSONField(default=list)
    screenshots = models.JSONField(default=list)  # List of URLs
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    submitted_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'submissions'
        ordering = ['-submitted_at']

    def __str__(self):
        return self.title


class JudgingScore(models.Model):
    """Score given by a judge for a submission on a rubric criterion."""
    
    submission = models.ForeignKey(Submission, on_delete=models.CASCADE, related_name='scores')
    rubric = models.ForeignKey(JudgingRubric, on_delete=models.CASCADE)
    judge_user_id = models.IntegerField()
    score = models.IntegerField()
    feedback = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'judging_scores'
        unique_together = ('submission', 'rubric', 'judge_user_id')

    def __str__(self):
        return f"Score {self.score} for {self.submission.title}"
