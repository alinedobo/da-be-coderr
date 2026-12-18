from django.test import TestCase
from rest_framework.test import APITestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from rest_framework import status


User = get_user_model()


class RegistrationSuccessTests(APITestCase):

    def setUp(self):
        self.url = reverse('registration')
        self.data = {
            'username': 'anna',
            'email': 'anna@anna.anna',
            'password': '1234',
            'repeated_password': '1234',
            'type': 'customer'
            }
        self.response = self.client.post(self.url, self.data, format='json')

    def test_return_201(self):
        self.assertEqual(self.response.status_code, status.HTTP_201_CREATED)

    def test_user_created(self):
        self.assertEqual(User.objects.count(), 1)

    def test_user_token_created(self):
        created_user = User.objects.get(username=self.data['username'])
        token_exists = Token.objects.filter(user=created_user).exists()
        self.assertTrue(token_exists)

    def test_response_body_correct(self):
        created_user = User.objects.get(username=self.data['username'])
        self.assertEqual(self.response.data['username'], created_user.username)
        self.assertEqual(self.response.data['email'], created_user.email)
        self.assertEqual(self.response.data['token'], created_user.auth_token.key)
        self.assertEqual(self.response.data['user_id'], created_user.id)

    def test_type_field_saved(self):
        created_user = User.objects.get(username=self.data['username'])
        self.assertEqual(self.data['type'], created_user.type)
