from django.test import TestCase
from django.urls import reverse
from .models import User,Project,Invoice
from datetime import date
class AccessTests(TestCase):
    def setUp(self):
        self.a=User.objects.create_user('alice',password='test-password-123')
        self.b=User.objects.create_user('bob',password='test-password-123')
        self.p=Project.objects.create(name='Private project',client=self.a,deadline=date.today())
    def test_cross_client_denied(self):
        self.client.force_login(self.b)
        self.assertEqual(self.client.get(reverse('project',args=[self.p.pk])).status_code,404)
        self.assertEqual(self.client.get('/api/projects/').json(),[])
    def test_owner_access(self):
        self.client.force_login(self.a)
        self.assertEqual(self.client.get(reverse('project',args=[self.p.pk])).status_code,200)
    def test_public_registration_cannot_choose_role(self):
        self.client.post('/register/',{'username':'newclient','email':'new@example.com','password1':'Strong-test-123!','password2':'Strong-test-123!','role':'admin'})
        self.assertEqual(User.objects.get(username='newclient').role,'client')
