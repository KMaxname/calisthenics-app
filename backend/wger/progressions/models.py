# Standard Library
import datetime

# Django
from django.conf import settings
from django.db import models


class Skill(models.Model):
    """A target figure (pull-up, pistol squat...) made of ordered steps."""

    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class SkillStep(models.Model):
    """One step of a progression, from accessible to advanced."""

    METRIC_REPS = 'reps'
    METRIC_SECONDS = 'seconds'
    METRICS = ((METRIC_REPS, 'Répétitions'), (METRIC_SECONDS, 'Secondes'))

    skill = models.ForeignKey(Skill, related_name='steps', on_delete=models.CASCADE)
    order = models.PositiveSmallIntegerField()
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    metric = models.CharField(max_length=10, choices=METRICS, default=METRIC_REPS)
    target_sets = models.PositiveSmallIntegerField(default=3)
    target_value = models.PositiveSmallIntegerField()
    equipment = models.CharField(max_length=120, blank=True)

    class Meta:
        ordering = ['skill', 'order']
        unique_together = (('skill', 'order'),)

    def __str__(self):
        return f'{self.skill.name} #{self.order} {self.name}'


class UserSkill(models.Model):
    """A skill the user works on, with the step they are currently at."""

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    current_step = models.ForeignKey(
        SkillStep, null=True, blank=True, on_delete=models.SET_NULL, related_name='+'
    )
    is_goal = models.BooleanField(default=True)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = (('user', 'skill'),)


class StepLog(models.Model):
    """A performance on a step: number of sets and best value per set."""

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    step = models.ForeignKey(SkillStep, on_delete=models.CASCADE, related_name='logs')
    date = models.DateField(default=datetime.date.today)
    sets = models.PositiveSmallIntegerField()
    value = models.PositiveSmallIntegerField()
    notes = models.CharField(max_length=250, blank=True)
    validated = models.BooleanField(default=False)

    class Meta:
        ordering = ['-date', '-id']
