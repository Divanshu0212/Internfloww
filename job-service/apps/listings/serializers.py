from rest_framework import serializers
from .models import Company, Tag, Job


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ('id', 'name')


class CompanySerializer(serializers.ModelSerializer):
    jobs_count = serializers.SerializerMethodField()

    class Meta:
        model = Company
        fields = ('id', 'name', 'slug', 'logo_url', 'website', 'description',
                  'industry', 'size', 'headquarters', 'founded_year',
                  'glassdoor_rating', 'response_rate', 'return_offer_rate',
                  'jobs_count', 'created_at')

    def get_jobs_count(self, obj):
        return obj.jobs.filter(status='active').count()


class CompanyMinimalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ('id', 'name', 'slug', 'logo_url', 'industry')


class JobListSerializer(serializers.ModelSerializer):
    company = CompanyMinimalSerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Job
        fields = ('id', 'title', 'company', 'type', 'experience_level',
                  'location', 'is_remote', 'salary_min', 'salary_max',
                  'salary_currency', 'tags', 'application_deadline',
                  'start_date', 'duration', 'status', 'posted_at')


class JobDetailSerializer(serializers.ModelSerializer):
    company = CompanySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Job
        fields = '__all__'


class JobCreateSerializer(serializers.ModelSerializer):
    tag_names = serializers.ListField(
        child=serializers.CharField(), write_only=True, required=False
    )

    class Meta:
        model = Job
        exclude = ('tags', 'views_count', 'applications_count')

    def create(self, validated_data):
        tag_names = validated_data.pop('tag_names', [])
        job = Job.objects.create(**validated_data)
        for name in tag_names:
            tag, _ = Tag.objects.get_or_create(name=name.strip().lower())
            job.tags.add(tag)
        return job
