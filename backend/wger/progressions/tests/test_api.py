# Django
from django.contrib.auth.models import User

# Third Party
from rest_framework.test import APIClient
from django.test import TestCase

# wger
from wger.progressions.models import Skill, UserSkill


class ProgressionApiTestCase(TestCase):
    fixtures = ['languages']

    def setUp(self):
        self.user = User.objects.create_user('tester', 't@example.com', 'pw12345!')
        self.other = User.objects.create_user('other', 'o@example.com', 'pw12345!')
        self.client = APIClient()
        self.client.force_authenticate(self.user)
        self.skill = Skill.objects.get(slug='traction')
        self.steps = list(self.skill.steps.all())

    def start(self, step):
        return self.client.post(
            '/api/v2/user-skill/', {'skill': self.skill.id, 'current_step': step.id}, format='json'
        )

    def log(self, step, sets, value):
        return self.client.post(
            '/api/v2/step-log/', {'step': step.id, 'sets': sets, 'value': value}, format='json'
        )

    def test_seed_and_catalogue(self):
        self.assertEqual(Skill.objects.count(), 6)
        r = self.client.get('/api/v2/skill/')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(r.data['results'][0]['steps']) > 0, True)

    def test_requires_auth(self):
        self.assertIn(APIClient().get('/api/v2/skill/').status_code, (401, 403))

    def test_unlock_after_two_validated_sessions(self):
        self.assertEqual(self.start(self.steps[0]).status_code, 201)
        self.assertEqual(self.start(self.steps[0]).status_code, 400)  # already started
        s0 = self.steps[0]
        r = self.log(s0, 3, s0.target_value - 1)  # below target
        self.assertEqual(r.data['validated'], False)
        r = self.log(s0, 3, s0.target_value)
        self.assertEqual((r.data['validated'], r.data['advanced']), (True, False))
        r = self.log(s0, 3, s0.target_value)
        self.assertEqual(r.data['advanced'], True)
        us = UserSkill.objects.get(user=self.user)
        self.assertEqual(us.current_step_id, self.steps[1].id)

    def test_completion_on_last_step(self):
        last = self.steps[-1]
        self.start(last)
        self.log(last, last.target_sets, last.target_value)
        r = self.log(last, last.target_sets, last.target_value)
        self.assertEqual(r.data['completed'], True)
        self.assertIsNotNone(UserSkill.objects.get(user=self.user).completed_at)

    def test_log_requires_started_skill(self):
        self.assertEqual(self.log(self.steps[0], 3, 10).status_code, 400)

    def test_isolation_between_users(self):
        self.start(self.steps[0])
        other = APIClient()
        other.force_authenticate(self.other)
        self.assertEqual(other.get('/api/v2/user-skill/').data['count'], 0)

    def test_wrong_step_for_skill_rejected(self):
        other_skill = Skill.objects.exclude(pk=self.skill.pk).first()
        r = self.client.post(
            '/api/v2/user-skill/',
            {'skill': self.skill.id, 'current_step': other_skill.steps.first().id},
            format='json',
        )
        self.assertEqual(r.status_code, 400)
