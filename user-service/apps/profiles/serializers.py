from rest_framework import serializers
from .models import Profile, Skill, UserSkill, Experience, Education


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ('id', 'name', 'category')


class UserSkillSerializer(serializers.ModelSerializer):
    skill = SkillSerializer(read_only=True)
    skill_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = UserSkill
        fields = ('id', 'skill', 'skill_id', 'proficiency', 'years_experience')


class ExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Experience
        fields = ('id', 'title', 'company', 'type', 'location',
                  'start_date', 'end_date', 'is_current', 'description', 'technologies')


class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = ('id', 'institution', 'degree', 'field_of_study',
                  'start_year', 'end_year', 'gpa', 'activities')


class ProfileSerializer(serializers.ModelSerializer):
    user_skills = UserSkillSerializer(many=True, read_only=True)
    experiences = ExperienceSerializer(many=True, read_only=True)
    education = EducationSerializer(many=True, read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Profile
        fields = ('id', 'email', 'username', 'headline', 'major', 'gpa',
                  'resume_url', 'resume_file', 'portfolio_url',
                  'preferred_locations', 'preferred_roles', 'open_to_remote',
                  'user_skills', 'experiences', 'education',
                  'created_at', 'updated_at')
        read_only_fields = ('id', 'created_at', 'updated_at')


class ResumeUploadSerializer(serializers.Serializer):
    resume = serializers.FileField()
