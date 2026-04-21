from django.db import models


class CompanyForum(models.Model):
    """Company-specific discussion board."""
    company_name = models.CharField(max_length=200)
    company_slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField(blank=True)
    subscriber_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'company_forums'
        ordering = ['company_name']

    def __str__(self):
        return self.company_name


class Thread(models.Model):
    """Discussion thread within a company forum."""
    
    CATEGORY_CHOICES = [
        ('general', 'General Discussion'),
        ('interview', 'Interview Experience'),
        ('offer', 'Offers & Compensation'),
        ('culture', 'Company Culture'),
        ('tips', 'Application Tips'),
        ('ama', 'AMA'),
    ]
    
    forum = models.ForeignKey(CompanyForum, on_delete=models.CASCADE, related_name='threads')
    user_id = models.IntegerField()
    username = models.CharField(max_length=150, default='Anonymous')
    title = models.CharField(max_length=300)
    content = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='general')
    is_pinned = models.BooleanField(default=False)
    is_locked = models.BooleanField(default=False)
    is_anonymous = models.BooleanField(default=False)
    views_count = models.IntegerField(default=0)
    upvotes = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'threads'
        ordering = ['-is_pinned', '-created_at']

    def __str__(self):
        return self.title


class Post(models.Model):
    """Reply within a thread."""
    
    thread = models.ForeignKey(Thread, on_delete=models.CASCADE, related_name='posts')
    user_id = models.IntegerField()
    username = models.CharField(max_length=150, default='Anonymous')
    content = models.TextField()
    is_anonymous = models.BooleanField(default=False)
    upvotes = models.IntegerField(default=0)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='replies')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'posts'
        ordering = ['created_at']

    def __str__(self):
        return f"Post by {self.username} in {self.thread.title}"


class Vote(models.Model):
    """Upvote/downvote for threads and posts."""
    
    VOTE_CHOICES = [
        (1, 'Upvote'),
        (-1, 'Downvote'),
    ]
    
    user_id = models.IntegerField()
    thread = models.ForeignKey(Thread, null=True, blank=True, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, null=True, blank=True, on_delete=models.CASCADE)
    value = models.IntegerField(choices=VOTE_CHOICES, default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'votes'
        unique_together = [('user_id', 'thread'), ('user_id', 'post')]
