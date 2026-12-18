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

    def test_profile_created(self):
        created_user = User.objects.get(username=self.data['username'])
        self.assertEqual(created_user.location, "")
        self.assertEqual(created_user.first_name, "")
        self.assertEqual(created_user.last_name, "")
        self.assertEqual(created_user.tel, "")
        self.assertEqual(created_user.working_hours, "")
        self.assertEqual(created_user.description, "")


class RegistrationFailTest(APITestCase):

    def setUp(self):
        self.url = reverse('registration')

    def test_username_missing_return_400(self):
        self.data = {

            'password': '1234',
            'repeated_password': '1234',
            'type': 'customer'
            }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_email_missing_return_400(self):
        self.data = {
            'username': 'anna',
            'password': '1234',
            'repeated_password': '1234',
            'type': 'customer'
            }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_password_missing_return_400(self):
        self.data = {
            'username': 'anna',
            'email': 'anna@anna.anna',
            'repeated_password': '1234',
            'type': 'customer'
            }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_type_missing_return_400(self):
        self.data = {
            'username': 'anna',
            'password': '1234',
            'email': 'anna@anna.anna',
            'repeated_password': '1234',
            }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_password_nomatch_return_400(self):
        self.data = {
            'username': 'anna',
            'email': 'anna@anna.anna',
            'password': '1234',
            'repeated_password': '12345',
            'type': 'customer'
            }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_type_invalid_return_400(self):
        self.data = {
            'username': 'anna',
            'email': 'anna@anna.anna',
            'password': '1234',
            'repeated_password': '1234',
            'type': 'buh'
            }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_duplicate_username_return_400(self):
        User.objects.create_user(username='anna', password='1234')
        self.data = {
            'username': 'anna',
            'email': 'anna@anna.anna',
            'password': '1234',
            'repeated_password': '1234',
            'type': 'customer'
            }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_no_user_created_return_400(self):
        self.data = {
            'email': 'anna@anna.anna',
            'password': '1234',
            'repeated_password': '1234',
            'type': 'customer'
            }
        self.response = self.client.post(self.url, self.data, format='json')
        users = User.objects.count()
        self.assertEqual(users, 0)
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)