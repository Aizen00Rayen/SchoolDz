"""Long lists are served a page at a time: the total is the real number of
records and ?offset= reaches the older ones."""
from datetime import timedelta
from decimal import Decimal

from django.test import TestCase, override_settings
from django.utils import timezone
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from .models import Tenant, User, Student, Course, Group, Payment, ClassSession

API = '/api/v1/'


@override_settings(CACHES={'default': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache'}}, REST_FRAMEWORK={
    'DEFAULT_AUTHENTICATION_CLASSES': ['api.services.BearerTokenAuthentication'],
    'DEFAULT_PERMISSION_CLASSES': ['rest_framework.permissions.IsAuthenticated'],
    'DEFAULT_THROTTLE_CLASSES': [],
})
class ListPagingTests(TestCase):
    def setUp(self):
        self.tenant = Tenant.objects.create(name='School', slug='school', plan='premium', status='active')
        owner = User.objects.create_user(email='o@s.test', password='pw-12345678', name='O',
                                         tenant=self.tenant, role='owner')
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {Token.objects.create(user=owner).key}')

    def walk(self, path, page_size, total):
        """The first page, then the rest by offset; every record exactly once."""
        first = self.client.get(f'{API}{path}').json()
        self.assertEqual(len(first['items']), page_size)
        self.assertEqual(first['total'], total)
        rest = self.client.get(f'{API}{path}', {'offset': page_size}).json()
        self.assertEqual(rest['total'], total)
        self.assertEqual(len(rest['items']), total - page_size)
        self.assertEqual(len({r['id'] for r in first['items'] + rest['items']}), total)

    def test_students(self):
        Student.objects.bulk_create([
            Student(tenant=self.tenant, first_name=f'S{i}', last_name='X', student_code=f'STU-{i:05d}')
            for i in range(505)
        ])
        self.walk('students', 500, 505)

    def test_payments(self):
        student = Student.objects.create(tenant=self.tenant, first_name='A', last_name='B')
        Payment.objects.bulk_create([
            Payment(tenant=self.tenant, student=student, amount=Decimal('1'), invoice_number=f'INV-{i:06d}')
            for i in range(505)
        ])
        self.walk('payments', 500, 505)

    def test_sessions_sharing_a_start_time(self):
        start = timezone.now()
        course = Course.objects.create(tenant=self.tenant, title='Math', price=Decimal('500'))
        group = Group.objects.create(tenant=self.tenant, course=course, name='G')
        ClassSession.objects.bulk_create([
            ClassSession(tenant=self.tenant, group=group, course=course, start_at=start,
                         end_at=start + timedelta(hours=1))
            for _ in range(1005)
        ])
        self.walk('sessions', 1000, 1005)

    def test_a_bad_offset_is_treated_as_the_first_page(self):
        Student.objects.create(tenant=self.tenant, first_name='A', last_name='B')
        for offset in ('abc', '-5'):
            res = self.client.get(f'{API}students', {'offset': offset})
            self.assertEqual(res.status_code, 200)
            self.assertEqual(len(res.json()['items']), 1)
