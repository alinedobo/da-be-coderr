from django.test import TestCase
from rest_framework.test import APITestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import force_authenticate


User = get_user_model()


class UserProfileSuccessTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            )
        self.userTwo = User.objects.create_user(
            username='ben',
            password='1234',
            first_name='ben',
            last_name='idontremember',
            email='ben@ben',
            location='berlin',
            tel='0',
            description='benji',
            working_hours='never',
            type='customer'
            )
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('profile-detail', kwargs={'pk': self.userTwo.id})
        self.response = self.client.get(self.url)

    def test_return_200(self):
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_body_contains_all_fields(self):
        data = self.response.data
        self.assertEqual(data['user'], self.userTwo.id)
        self.assertEqual(data['username'], self.userTwo.username)
        self.assertEqual(data['first_name'], self.userTwo.first_name)
        self.assertEqual(data['last_name'], self.userTwo.last_name)
        self.assertEqual(data['email'], self.userTwo.email)
        self.assertEqual(data['file'], self.userTwo.file)
        self.assertEqual(data['location'], self.userTwo.location)
        self.assertEqual(data['tel'], self.userTwo.tel)
        self.assertEqual(data['description'], self.userTwo.description)
        self.assertEqual(data['working_hours'], self.userTwo.working_hours)
        self.assertEqual(data['type'], self.userTwo.type)
        self.assertIn('created_at', data)

    def test_empty_fields_not_null(self):
        self.userThree = User.objects.create_user(
            username='aline',
            password='1234',
            email='aline@aline',
            type='customer'
            )
        self.url = reverse('profile-detail', kwargs={'pk': self.userThree.id})
        self.response = self.client.get(self.url)
        data = self.response.data
        self.assertEqual(data['first_name'], "")
        self.assertEqual(data['last_name'], "")
        self.assertEqual(data['location'], "")
        self.assertEqual(data['tel'], "")
        self.assertEqual(data['description'], "")
        self.assertEqual(data['working_hours'], "")


class UserProfileFailTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            )
        self.userTwo = User.objects.create_user(
            username='ben',
            password='1234',
            first_name='ben',
            last_name='idontremember',
            email='ben@ben',
            location='berlin',
            tel='0',
            description='benji',
            working_hours='never',
            type='customer'
            )

    def test_user_not_logged_in_return_401(self):
        self.url = reverse('profile-detail', kwargs={'pk': self.userTwo.id})
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_profile_not_exist_return_404(self):
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('profile-detail', kwargs={'pk': 9999})
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_404_NOT_FOUND)

