# Third Party
from rest_framework import serializers

# wger
from wger.progressions.models import (
    Skill,
    SkillStep,
    StepLog,
    UserSkill,
)
from wger.progressions.services import (
    ADVANCE_AFTER,
    current_streak,
    is_validated,
)


class SkillStepSerializer(serializers.ModelSerializer):
    class Meta:
        model = SkillStep
        fields = [
            'id', 'order', 'name', 'description', 'metric',
            'target_sets', 'target_value', 'equipment',
        ]


class SkillSerializer(serializers.ModelSerializer):
    steps = SkillStepSerializer(many=True, read_only=True)

    class Meta:
        model = Skill
        fields = ['id', 'slug', 'name', 'description', 'order', 'steps']


class UserSkillSerializer(serializers.ModelSerializer):
    streak = serializers.SerializerMethodField()
    advance_after = serializers.SerializerMethodField()

    class Meta:
        model = UserSkill
        fields = [
            'id', 'skill', 'current_step', 'is_goal',
            'started_at', 'completed_at', 'streak', 'advance_after',
        ]
        read_only_fields = ['started_at', 'completed_at']

    def get_streak(self, obj):
        return current_streak(obj)

    def get_advance_after(self, obj):
        return ADVANCE_AFTER

    def validate(self, attrs):
        if self.instance and 'skill' in attrs and attrs['skill'] != self.instance.skill:
            raise serializers.ValidationError('Le parcours ne peut pas être modifié.')
        skill = attrs.get('skill') or (self.instance.skill if self.instance else None)
        step = attrs.get('current_step')
        if step is not None and step.skill_id != skill.pk:
            raise serializers.ValidationError("Cette étape n'appartient pas au parcours.")
        if step is None and not self.instance:
            attrs['current_step'] = skill.steps.order_by('order').first()
        return attrs


class StepLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = StepLog
        fields = ['id', 'step', 'date', 'sets', 'value', 'notes', 'validated']
        read_only_fields = ['validated']

    def validate_sets(self, value):
        if value < 1 or value > 50:
            raise serializers.ValidationError('Nombre de séries invalide.')
        return value

    def validate_value(self, value):
        if value < 1 or value > 600:
            raise serializers.ValidationError('Valeur invalide.')
        return value

    def create(self, validated_data):
        step = validated_data['step']
        validated_data['validated'] = is_validated(
            step, validated_data['sets'], validated_data['value']
        )
        return super().create(validated_data)
