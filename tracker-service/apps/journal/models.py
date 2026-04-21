from django.db import models


class JournalEntry(models.Model):
    """Interview notes/journal for each round."""
    
    ROUND_TYPE_CHOICES = [
        ('phone_screen', 'Phone Screen'),
        ('technical', 'Technical'),
        ('behavioral', 'Behavioral'),
        ('system_design', 'System Design'),
        ('coding', 'Coding Challenge'),
        ('onsite', 'On-site'),
        ('final', 'Final Round'),
        ('other', 'Other'),
    ]
    
    SENTIMENT_CHOICES = [
        ('positive', 'Positive'),
        ('neutral', 'Neutral'),
        ('negative', 'Negative'),
    ]
    
    application_id = models.IntegerField(db_index=True)
    user_id = models.IntegerField(db_index=True)
    round_type = models.CharField(max_length=20, choices=ROUND_TYPE_CHOICES, default='other')
    round_number = models.IntegerField(default=1)
    interviewer_name = models.CharField(max_length=200, blank=True)
    date = models.DateTimeField()
    duration_minutes = models.IntegerField(null=True, blank=True)
    questions = models.JSONField(default=list, blank=True)  # List of questions asked
    notes = models.TextField(blank=True)
    sentiment = models.CharField(max_length=20, choices=SENTIMENT_CHOICES, default='neutral')
    difficulty = models.IntegerField(null=True, blank=True)  # 1-10
    follow_up_needed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'journal_entries'
        ordering = ['-date']

    def __str__(self):
        return f"Round {self.round_number} - {self.round_type}"
