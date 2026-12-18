from django.test import TestCase
from rest_framework.test import APITestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from rest_framework import status


User = get_user_model()


class UserAuthentication(APITestCase):

    def setUp(self):
        pass

    def test_registration_return_201(self):
        url = reverse('registration')
        data = {
            'username': 'anna',
            'email' : 'anna@anna.anna',
            'password': '1234',
            'repeated_password': '1234',
            'type': 'customer'
            }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)