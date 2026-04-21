from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Registration
from .serializers import RegistrationSerializer


class RegisterForHackathonView(APIView):
    """Register for a hackathon."""

    def post(self, request, hackathon_id):
        if Registration.objects.filter(
            hackathon_id=hackathon_id, user_id=request.user.id
        ).exists():
            return Response(
                {'error': 'Already registered'},
                status=status.HTTP_400_BAD_REQUEST
            )

        reg = Registration.objects.create(
            hackathon_id=hackathon_id,
            user_id=request.user.id,
            skills=request.data.get('skills', []),
            interests=request.data.get('interests', []),
            experience_level=request.data.get('experience_level', ''),
            dietary_restrictions=request.data.get('dietary_restrictions', ''),
            t_shirt_size=request.data.get('t_shirt_size', ''),
        )
        return Response(
            RegistrationSerializer(reg).data,
            status=status.HTTP_201_CREATED
        )


class RegistrationStatusView(APIView):
    """Check registration status."""

    def get(self, request, hackathon_id):
        try:
            reg = Registration.objects.get(
                hackathon_id=hackathon_id, user_id=request.user.id
            )
            return Response(RegistrationSerializer(reg).data)
        except Registration.DoesNotExist:
            return Response({'registered': False})


class HackathonParticipantsView(generics.ListAPIView):
    """List participants for a hackathon."""
    serializer_class = RegistrationSerializer

    def get_queryset(self):
        return Registration.objects.filter(
            hackathon_id=self.kwargs['hackathon_id'],
            status__in=['registered', 'confirmed', 'checked_in']
        )
