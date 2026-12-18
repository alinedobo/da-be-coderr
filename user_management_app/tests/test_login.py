from django.test import TestCase
from rest_framework.test import APITestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from rest_framework import status


User = get_user_model()


class LoginSuccessTests(APITestCase):

    def setUp(self):
        self.url = reverse('login')
        self.user = User.objects.create_user(
            username='anna',
            password='1234',
            email='email@email.com'
            )
        self.data = {
            'username': 'anna',
            'password': '1234',
            }
        self.response = self.client.post(self.url, self.data, format='json')

    def test_login_success_return_200(self):
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_login_response_correct_return_200(self):
        self.assertEqual(self.user.username, self.response.data['username'])
        self.assertEqual(self.user.email, self.response.data['email'])
        self.assertEqual(self.user.id, self.response.data['user_id'])
        self.assertIn('token', self.response.data)
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)