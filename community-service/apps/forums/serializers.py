from rest_framework import serializers
from .models import CompanyForum, Thread, Post


class PostSerializer(serializers.ModelSerializer):
    replies = serializers.SerializerMethodField()
    display_name = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ('id', 'thread', 'user_id', 'display_name', 'content',
                  'is_anonymous', 'upvotes', 'parent', 'replies',
                  'created_at', 'updated_at')
        read_only_fields = ('id', 'upvotes', 'created_at', 'updated_at')

    def get_replies(self, obj):
        replies = obj.replies.all()[:10]
        return PostSerializer(replies, many=True).data

    def get_display_name(self, obj):
        return 'Anonymous' if obj.is_anonymous else obj.username


class ThreadSerializer(serializers.ModelSerializer):
    posts_count = serializers.SerializerMethodField()
    display_name = serializers.SerializerMethodField()

    class Meta:
        model = Thread
        fields = ('id', 'forum', 'user_id', 'display_name', 'title', 'content',
                  'category', 'is_pinned', 'is_locked', 'is_anonymous',
                  'views_count', 'upvotes', 'posts_count',
                  'created_at', 'updated_at')
        read_only_fields = ('id', 'views_count', 'upvotes', 'created_at', 'updated_at')

    def get_posts_count(self, obj):
        return obj.posts.count()

    def get_display_name(self, obj):
        return 'Anonymous' if obj.is_anonymous else obj.username


class CompanyForumSerializer(serializers.ModelSerializer):
    threads_count = serializers.SerializerMethodField()

    class Meta:
        model = CompanyForum
        fields = ('id', 'company_name', 'company_slug', 'description',
                  'subscriber_count', 'threads_count', 'created_at')

    def get_threads_count(self, obj):
        return obj.threads.count()
