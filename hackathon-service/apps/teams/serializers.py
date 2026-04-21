from rest_framework import serializers
from .models import Team, TeamMember, TeamInvite


class TeamMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeamMember
        fields = ('id', 'user_id', 'username', 'role', 'skills', 'joined_at')


class TeamSerializer(serializers.ModelSerializer):
    members = TeamMemberSerializer(many=True, read_only=True)
    members_count = serializers.SerializerMethodField()

    class Meta:
        model = Team
        fields = ('id', 'hackathon_id', 'name', 'description', 'leader_user_id',
                  'looking_for_members', 'required_skills', 'max_size',
                  'members', 'members_count', 'created_at')

    def get_members_count(self, obj):
        return obj.members.count()


class TeamInviteSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeamInvite
        fields = '__all__'
        read_only_fields = ('id', 'created_at')
