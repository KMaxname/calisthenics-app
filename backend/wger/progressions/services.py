# Django
from django.utils import timezone

# wger
from wger.progressions.models import StepLog

# A step is passed after this many validated sessions in a row.
ADVANCE_AFTER = 2


def is_validated(step, sets, value):
    return sets >= step.target_sets and value >= step.target_value


def current_streak(user_skill):
    """Validated sessions in a row on the current step (max ADVANCE_AFTER)."""
    if not user_skill.current_step_id:
        return 0
    logs = StepLog.objects.filter(user=user_skill.user, step=user_skill.current_step)[
        :ADVANCE_AFTER
    ]
    streak = 0
    for log in logs:
        if not log.validated:
            break
        streak += 1
    return streak


def register_log(user_skill, log):
    """Unlock the next step when enough validated sessions are chained."""
    result = {'advanced': False, 'completed': False}
    if log.step_id != user_skill.current_step_id or not log.validated:
        return result
    if current_streak(user_skill) < ADVANCE_AFTER:
        return result
    nxt = (
        user_skill.skill.steps.filter(order__gt=user_skill.current_step.order)
        .order_by('order')
        .first()
    )
    if nxt:
        user_skill.current_step = nxt
        result['advanced'] = True
    else:
        user_skill.completed_at = timezone.now()
        result['completed'] = True
    user_skill.save()
    return result
