from rest_framework import serializers
from .models import Hackathon, Track, Prize, HackathonTag


class TrackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Track
        fields = ('id', 'name', 'description', 'prize_amount')


class PrizeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prize
        fields = ('id', 'track', 'name', 'description', 'value', 'rank')


class HackathonTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = HackathonTag
        fields = ('id', 'name')


class HackathonListSerializer(serializers.ModelSerializer):
    tracks = TrackSerializer(many=True, read_only=True)
    prizes = PrizeSerializer(many=True, read_only=True)
    tags = serializers.SerializerMethodField()
    participants_count = serializers.SerializerMethodField()

    class Meta:
        model = Hackathon
        fields = ('id', 'title', 'slug', 'short_description', 'organizer_name',
                  'website_url', 'registration_url', 'logo_url', 'banner_url',
                  'format', 'location', 'start_date', 'end_date',
                  'registration_deadline', 'max_participants', 'max_team_size',
                  'eligibility', 'status', 'source', 'prize_pool', 'prize_currency',
                  'is_featured', 'tracks', 'prizes', 'tags', 'participants_count',
                  'sponsors', 'contact_email')

    def get_tags(self, obj):
        return list(obj.tag_relations.values_list('tag__name', flat=True))

    def get_participants_count(self, obj):
        return getattr(obj, '_participants_count', obj.max_participants or 0)


class HackathonDetailSerializer(serializers.ModelSerializer):
    tracks = TrackSerializer(many=True, read_only=True)
    prizes = PrizeSerializer(many=True, read_only=True)
    tags = serializers.SerializerMethodField()

    class Meta:
        model = Hackathon
        fields = '__all__'

    def get_tags(self, obj):
        return list(obj.tag_relations.values_list('tag__name', flat=True))


class HackathonCreateSerializer(serializers.ModelSerializer):
    tracks = TrackSerializer(many=True, required=False)
    tag_names = serializers.ListField(child=serializers.CharField(), required=False)

    class Meta:
        model = Hackathon
        exclude = ('created_at', 'updated_at')
        extra_kwargs = {
            'slug': {
                'error_messages': {
                    'unique': "Hackathon name already exists."
                }
            }
        }

    def create(self, validated_data):
        tracks_data = validated_data.pop('tracks', [])
        tag_names = validated_data.pop('tag_names', [])
        hackathon = Hackathon.objects.create(**validated_data)
        
        for track_data in tracks_data:
            Track.objects.create(hackathon=hackathon, **track_data)
        
        from .models import HackathonTagRelation
        
        # Deduplicate and clean tags
        unique_tags = {t.strip().lower() for t in tag_names if t.strip()}
        
        for name in unique_tags:
            tag, _ = HackathonTag.objects.get_or_create(name=name)
            HackathonTagRelation.objects.get_or_create(hackathon=hackathon, tag=tag)
        
        return hackathon
