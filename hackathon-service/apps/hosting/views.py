from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.utils import timezone
from django.db.models import Sum, F
from .models import JudgingRubric, Submission, JudgingScore
from .serializers import JudgingRubricSerializer, SubmissionSerializer, JudgingScoreSerializer


class SubmissionListCreateView(generics.ListCreateAPIView):
    serializer_class = SubmissionSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        hackathon_id = self.kwargs.get('hackathon_id')
        return Submission.objects.filter(hackathon_id=hackathon_id).prefetch_related('scores__rubric')

    def perform_create(self, serializer):
        serializer.save(
            user_id=self.request.user.id,
            hackathon_id=self.kwargs['hackathon_id'],
            status='submitted',
            submitted_at=timezone.now()
        )


class SubmissionDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = SubmissionSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        return Submission.objects.prefetch_related('scores__rubric')


class JudgingRubricView(generics.ListCreateAPIView):
    serializer_class = JudgingRubricSerializer

    def get_queryset(self):
        return JudgingRubric.objects.filter(hackathon_id=self.kwargs['hackathon_id'])

    def perform_create(self, serializer):
        serializer.save(hackathon_id=self.kwargs['hackathon_id'])


class ScoreSubmissionView(APIView):
    """Submit a judging score for a submission."""

    def post(self, request, submission_id):
        rubric_id = request.data.get('rubric_id')
        score_value = request.data.get('score')
        feedback = request.data.get('feedback', '')

        score, created = JudgingScore.objects.update_or_create(
            submission_id=submission_id,
            rubric_id=rubric_id,
            judge_user_id=request.user.id,
            defaults={'score': score_value, 'feedback': feedback}
        )
        return Response(JudgingScoreSerializer(score).data)


class LeaderboardView(APIView):
    """Get hackathon leaderboard with ranked submissions."""
    permission_classes = [permissions.AllowAny]

    def get(self, request, hackathon_id):
        submissions = Submission.objects.filter(
            hackathon_id=hackathon_id,
            status__in=['submitted', 'judged']
        ).prefetch_related('scores__rubric')

        leaderboard = []
        for sub in submissions:
            scores = sub.scores.all()
            total = sum(s.score * s.rubric.weight for s in scores) if scores else 0
            leaderboard.append({
                'submission_id': sub.id,
                'title': sub.title,
                'team_id': sub.team_id,
                'total_score': round(total, 2),
                'num_judges': len(set(s.judge_user_id for s in scores)),
                'github_url': sub.github_url,
                'demo_url': sub.demo_url,
            })

        leaderboard.sort(key=lambda x: x['total_score'], reverse=True)
        for i, entry in enumerate(leaderboard):
            entry['rank'] = i + 1

        return Response(leaderboard)
