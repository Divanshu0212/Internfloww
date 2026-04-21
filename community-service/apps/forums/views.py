from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import CompanyForum, Thread, Post, Vote
from .serializers import CompanyForumSerializer, ThreadSerializer, PostSerializer


class ForumListView(generics.ListCreateAPIView):
    queryset = CompanyForum.objects.all()
    serializer_class = CompanyForumSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]


class ForumDetailView(generics.RetrieveAPIView):
    queryset = CompanyForum.objects.all()
    serializer_class = CompanyForumSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'company_slug'


class ThreadListCreateView(generics.ListCreateAPIView):
    serializer_class = ThreadSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        company_slug = self.kwargs['company_slug']
        return Thread.objects.filter(forum__company_slug=company_slug)

    def perform_create(self, serializer):
        forum = CompanyForum.objects.get(company_slug=self.kwargs['company_slug'])
        serializer.save(
            forum=forum,
            user_id=self.request.user.id,
            username=self.request.user.username
        )


class ThreadDetailView(generics.RetrieveAPIView):
    serializer_class = ThreadSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        return Thread.objects.filter(forum__company_slug=self.kwargs['company_slug'])

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.views_count += 1
        instance.save(update_fields=['views_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)


class PostListCreateView(generics.ListCreateAPIView):
    serializer_class = PostSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        return Post.objects.filter(
            thread_id=self.kwargs['thread_id'],
            parent__isnull=True
        )

    def perform_create(self, serializer):
        serializer.save(
            thread_id=self.kwargs['thread_id'],
            user_id=self.request.user.id,
            username=self.request.user.username
        )


class VoteView(APIView):
    """Upvote or downvote a thread or post."""

    def post(self, request):
        thread_id = request.data.get('thread_id')
        post_id = request.data.get('post_id')
        value = request.data.get('value', 1)

        if thread_id:
            vote, created = Vote.objects.update_or_create(
                user_id=request.user.id, thread_id=thread_id,
                defaults={'value': value}
            )
            thread = Thread.objects.get(id=thread_id)
            thread.upvotes = Vote.objects.filter(thread_id=thread_id).count()
            thread.save()
        elif post_id:
            vote, created = Vote.objects.update_or_create(
                user_id=request.user.id, post_id=post_id,
                defaults={'value': value}
            )
            post = Post.objects.get(id=post_id)
            post.upvotes = Vote.objects.filter(post_id=post_id).count()
            post.save()

        return Response({'status': 'voted'})
