from rest_framework import serializers
from .models import JudgingRubric, Submission, JudgingScore


class JudgingRubricSerializer(serializers.ModelSerializer):
    class Meta:
        model = JudgingRubric
        fields = '__all__'


class JudgingScoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = JudgingScore
        fields = '__all__'
        read_only_fields = ('id', 'created_at')


class SubmissionSerializer(serializers.ModelSerializer):
    scores = JudgingScoreSerializer(many=True, read_only=True)
    total_score = serializers.SerializerMethodField()

    class Meta:
        model = Submission
        fields = '__all__'
        read_only_fields = ('id', 'submitted_at', 'created_at', 'updated_at')

    def get_total_score(self, obj):
        scores = obj.scores.all()
        if not scores:
            return None
        return sum(s.score * s.rubric.weight for s in scores)
