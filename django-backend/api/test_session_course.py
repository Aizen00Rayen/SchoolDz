"""A session's course comes from its group. Moving a session to another group
must take the course with it, or debts and teacher pay read the wrong course."""
from datetime import timedelta
from decimal import Decimal

from django.test import TestCase, override_settings
from django.utils import timezone
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from .models import Tenant, User, Teacher, Course, Group, ClassSession

API = '/api/v1/'


@override_settings(CACHES={'default': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache'}}, REST_FRAMEWORK={
    'DEFAULT_AUTHENTICATION_CLASSES': ['api.services.BearerTokenAuthentication'],
    'DEFAULT_PERMISSION_CLASSES': ['rest_framework.permissions.IsAuthenticated'],
    'DEFAULT_THROTTLE_CLASSES': [],
})
class SessionCourseTests(TestCase):
    def setUp(self):
        self.tenant = Tenant.objects.create(name='School', slug='school', plan='premium', status='active')
        owner = User.objects.create_user(email='o@s.test', password='pw-12345678', name='O',
                                         tenant=self.tenant, role='owner')
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {Token.objects.create(user=owner).key}')
        self.teacher = Teacher.objects.create(tenant=self.tenant, first_name='T', last_name='T')
        self.math3, self.g_math3 = self.make_group('Math 3', '500')
        self.math2, self.g_math2 = self.make_group('Math 2', '400')
        start = timezone.now()
        self.session = ClassSession.objects.create(
            tenant=self.tenant, group=self.g_math2, course=self.math2, teacher=self.teacher,
            start_at=start, end_at=start + timedelta(hours=1))

    def make_group(self, title, price):
        course = Course.objects.create(tenant=self.tenant, title=title, price=Decimal(price),
                                       pricing_type='per_session')
        return course, Group.objects.create(tenant=self.tenant, course=course, teacher=self.teacher, name=title)

    def edit(self, method, **changes):
        url = f'{API}sessions/{self.session.pk}'
        body = changes
        if method == 'put':
            # What the edit form sends: the whole row, old course_id included.
            row = self.client.get(url).json()
            body = {**row, **changes}
        res = getattr(self.client, method)(url, body, format='json')
        self.assertEqual(res.status_code, 200, res.content[:400])
        self.session.refresh_from_db()

    def test_moving_to_another_group_takes_that_groups_course(self):
        self.edit('put', group_id=self.g_math3.pk)
        self.assertEqual(self.session.course_id, self.math3.pk)

    def test_partial_update_of_the_group_also_takes_its_course(self):
        self.edit('patch', group_id=self.g_math3.pk)
        self.assertEqual(self.session.course_id, self.math3.pk)

    def test_editing_without_changing_group_keeps_the_course_it_was_held_under(self):
        # The group's course was changed after this session took place.
        Group.objects.filter(pk=self.g_math2.pk).update(course=self.math3)
        self.edit('put', status='completed')
        self.assertEqual(self.session.course_id, self.math2.pk)
