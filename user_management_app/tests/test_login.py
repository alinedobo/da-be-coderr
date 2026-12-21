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

    def test_correst_user_token(self):
        self.assertEqual(self.response.data['token'], self.user.auth_token.key)


class LoginFailTests(APITestCase):

    def setUp(self):
        self.url = reverse('login')
        self.user = User.objects.create_user(
            username='anna',
            password='1234',
            email='email@email.com'
            )

    def test_wrong_username_return_400(self):
        self.data = {
            'username': 'an_na',
            'password': '1234',
            }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_wrong_password_return_400(self):
        self.data = {
            'username': 'anna',
            'password': '12345',
            }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_no_username_return_400(self):
        self.data = {
            'password': '12345',
            }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_no_password_return_400(self):
        self.data = {
            'username': 'anna',
            }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_no_returned_return_400(self):
        self.data = {
            'username': 'anna',
            'password': '123456',
            }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertNotIn('token', self.response.data)
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_same_error_message(self):
        self.data = {
            'username': 'anNna',
            'password': '1234',
            }
        self.response_wrong_username = self.client.post(self.url, self.data, format='json')
        self.data = {
            'username': 'anna',
            'password': '12345',
            }
        self.response_wrong_password = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response_wrong_username.data['non_field_errors'][0], self.response_wrong_password.data['non_field_errors'][0])