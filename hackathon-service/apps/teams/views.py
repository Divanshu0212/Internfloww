from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Team, TeamMember, TeamInvite
from .serializers import TeamSerializer, TeamMemberSerializer, TeamInviteSerializer


class TeamListCreateView(generics.ListCreateAPIView):
    serializer_class = TeamSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        hackathon_id = self.request.query_params.get('hackathon_id')
        queryset = Team.objects.prefetch_related('members')
        if hackathon_id:
            queryset = queryset.filter(hackathon_id=hackathon_id)
        return queryset

    def perform_create(self, serializer):
        team = serializer.save(leader_user_id=self.request.user.id)
        # Auto-add leader as member
        TeamMember.objects.create(
            team=team,
            user_id=self.request.user.id,
            username=self.request.user.username,
            role='leader'
        )


class TeamDetailView(generics.RetrieveUpdateAPIView):
    queryset = Team.objects.prefetch_related('members')
    serializer_class = TeamSerializer
    permission_classes = [permissions.AllowAny]


class JoinTeamView(APIView):
    """Join a team."""

    def post(self, request, team_id):
        try:
            team = Team.objects.get(id=team_id)
        except Team.DoesNotExist:
            return Response({'error': 'Team not found'}, status=status.HTTP_404_NOT_FOUND)

        if team.members.count() >= team.max_size:
            return Response({'error': 'Team is full'}, status=status.HTTP_400_BAD_REQUEST)

        if team.members.filter(user_id=request.user.id).exists():
            return Response({'error': 'Already a member'}, status=status.HTTP_400_BAD_REQUEST)

        member = TeamMember.objects.create(
            team=team,
            user_id=request.user.id,
            username=request.user.username,
            role='member',
            skills=request.data.get('skills', [])
        )
        return Response(TeamMemberSerializer(member).data, status=status.HTTP_201_CREATED)


class LeaveTeamView(APIView):
    """Leave a team."""

    def post(self, request, team_id):
        TeamMember.objects.filter(team_id=team_id, user_id=request.user.id).delete()
        return Response({'status': 'left team'})


class TeamMatchingView(APIView):
    """Find teams looking for members with matching skills."""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        hackathon_id = request.query_params.get('hackathon_id')
        skills = request.query_params.getlist('skills', [])

        teams = Team.objects.filter(
            hackathon_id=hackathon_id,
            looking_for_members=True
        ).prefetch_related('members')

        # Simple skill matching
        results = []
        for team in teams:
            if team.members.count() < team.max_size:
                match_score = 0
                if skills and team.required_skills:
                    overlap = set(s.lower() for s in skills) & set(s.lower() for s in team.required_skills)
                    match_score = len(overlap) / max(len(team.required_skills), 1) * 100
                results.append({
                    **TeamSerializer(team).data,
                    'match_score': round(match_score, 1)
                })

        results.sort(key=lambda x: x['match_score'], reverse=True)
        return Response(results)
