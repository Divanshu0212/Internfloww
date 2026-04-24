from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from .models import Profile, Skill, UserSkill, Experience, Education, Project
from .serializers import (
    ProfileSerializer, SkillSerializer, UserSkillSerializer,
    ExperienceSerializer, EducationSerializer, ProjectSerializer,
    ResumeUploadSerializer,
)


class ProfileDetailView(generics.RetrieveUpdateAPIView):
    """Get or update a user profile."""
    serializer_class = ProfileSerializer

    def get_object(self):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return profile


class ProfileByIdView(generics.RetrieveAPIView):
    """Get a profile by user ID (public)."""
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'user_id'
    lookup_url_kwarg = 'id'


class SkillListView(generics.ListCreateAPIView):
    """List all skills or create a new one."""
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    permission_classes = [permissions.AllowAny]


class UserSkillView(APIView):
    """Manage user's skills."""

    def get(self, request):
        profile, _ = Profile.objects.get_or_create(user=request.user)
        skills = UserSkill.objects.filter(profile=profile)
        serializer = UserSkillSerializer(skills, many=True)
        return Response(serializer.data)

    def put(self, request):
        """Bulk update user skills."""
        profile, _ = Profile.objects.get_or_create(user=request.user)
        # Clear existing and recreate
        UserSkill.objects.filter(profile=profile).delete()
        skills_data = request.data.get('skills', [])
        created = []
        for skill_data in skills_data:
            skill, _ = Skill.objects.get_or_create(
                name=skill_data['name'],
                defaults={'category': skill_data.get('category', '')}
            )
            us = UserSkill.objects.create(
                profile=profile,
                skill=skill,
                proficiency=skill_data.get('proficiency', 'intermediate'),
                years_experience=skill_data.get('years_experience', 0)
            )
            created.append(us)
        serializer = UserSkillSerializer(created, many=True)
        return Response(serializer.data)


class ExperienceListCreateView(generics.ListCreateAPIView):
    """List or add experiences."""
    serializer_class = ExperienceSerializer

    def get_queryset(self):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return Experience.objects.filter(profile=profile)

    def perform_create(self, serializer):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        serializer.save(profile=profile)


class ExperienceDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Get, update, or delete an experience."""
    serializer_class = ExperienceSerializer

    def get_queryset(self):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return Experience.objects.filter(profile=profile)


class EducationListCreateView(generics.ListCreateAPIView):
    """List or add education entries."""
    serializer_class = EducationSerializer

    def get_queryset(self):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return Education.objects.filter(profile=profile)

    def perform_create(self, serializer):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        serializer.save(profile=profile)


class ProjectListCreateView(generics.ListCreateAPIView):
    """List or add projects."""
    serializer_class = ProjectSerializer

    def get_queryset(self):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return Project.objects.filter(profile=profile)

    def perform_create(self, serializer):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        serializer.save(profile=profile)


class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Get, update, or delete a project."""
    serializer_class = ProjectSerializer

    def get_queryset(self):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return Project.objects.filter(profile=profile)


class ResumeUploadView(APIView):
    """Upload resume file."""
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        serializer = ResumeUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        profile, _ = Profile.objects.get_or_create(user=request.user)
        profile.resume_file = serializer.validated_data['resume']
        profile.save()
        return Response({
            'message': 'Resume uploaded successfully',
            'url': profile.resume_file.url if profile.resume_file else None
        })
