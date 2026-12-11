# Third Party
from rest_framework import status, viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

# wger
from wger.progressions.api.serializers import (
    SkillSerializer,
    StepLogSerializer,
    UserSkillSerializer,
)
from wger.progressions.models import (
    Skill,
    StepLog,
    UserSkill,
)
from wger.progressions.services import register_log


class SkillViewSet(viewsets.ReadOnlyModelViewSet):
    """Catalogue of progressions (read only)."""

    serializer_class = SkillSerializer
    permission_classes = (IsAuthenticated,)
    queryset = Skill.objects.prefetch_related('steps')


class UserSkillViewSet(viewsets.ModelViewSet):
    """Skills the current user works on."""

    serializer_class = UserSkillSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return UserSkill.objects.none()
        return UserSkill.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        skill = serializer.validated_data['skill']
        if UserSkill.objects.filter(user=self.request.user, skill=skill).exists():
            raise ValidationError('Ce parcours est déjà commencé.')
        serializer.save(user=self.request.user)


class StepLogViewSet(viewsets.ModelViewSet):
    """Performances of the current user, with automatic step unlocking."""

    serializer_class = StepLogSerializer
    permission_classes = (IsAuthenticated,)
    ordering_fields = ['date', 'id']

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return StepLog.objects.none()
        qs = StepLog.objects.filter(user=self.request.user)
        step = self.request.query_params.get('step')
        skill = self.request.query_params.get('skill')
        if step:
            qs = qs.filter(step_id=step)
        if skill:
            qs = qs.filter(step__skill_id=skill)
        return qs

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        step = serializer.validated_data['step']
        user_skill = UserSkill.objects.filter(user=request.user, skill=step.skill).first()
        if user_skill is None:
            raise ValidationError("Commence d'abord ce parcours.")
        log = serializer.save(user=request.user)
        progress = register_log(user_skill, log)
        data = dict(serializer.data)
        data.update(progress)
        return Response(data, status=status.HTTP_201_CREATED)
