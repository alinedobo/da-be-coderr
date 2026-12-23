from django.test import TestCase
from rest_framework.test import APITestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import force_authenticate


User = get_user_model()


class GetUserProfileSuccessTests(APITestCase):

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


class GetUserProfileFailTests(APITestCase):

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


class PatchUserProfileSuccessTests(APITestCase):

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
        self.client.force_authenticate(user=self.userTwo)

    def test_patch_successful_return_200(self):
        self.url = reverse('profile-detail', kwargs={'pk': self.userTwo.id})
        patch_data = {
            'first_name': 'notanna',
            'last_name': 'anon'
        }
        self.response = self.client.patch(self.url, patch_data)
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_data_saved_in_db(self):
        self.url = reverse('profile-detail', kwargs={'pk': self.userTwo.id})
        patch_data = {
            'first_name': 'notanna',
            'last_name': 'anon'
        }
        self.response = self.client.patch(self.url, patch_data)
        self.userTwo.refresh_from_db()
        self.assertEqual(patch_data['first_name'], self.userTwo.first_name)
        self.assertEqual(patch_data['last_name'], self.userTwo.last_name)

    def test_unpatched_fields_unchanged(self):
        self.url = reverse('profile-detail', kwargs={'pk': self.userTwo.id})
        patch_data = {
            'first_name': 'notanna',
            'last_name': 'anon'
        }
        self.response = self.client.patch(self.url, patch_data)
        self.userTwo.refresh_from_db()
        self.assertEqual(self.userTwo.email, 'ben@ben')
        self.assertEqual(self.userTwo.location, 'berlin')
        self.assertEqual(self.userTwo.tel, '0')
        self.assertEqual(self.userTwo.description, 'benji')
        self.assertEqual(self.userTwo.working_hours, 'never')
        self.assertEqual(self.userTwo.type, 'customer')

    def test_patch_response_body_contains_all_fields(self):
        self.url = reverse('profile-detail', kwargs={'pk': self.userTwo.id})
        patch_data = {
            'first_name': 'notanna',
            'last_name': 'anon'
        }
        self.response = self.client.patch(self.url, patch_data)
        self.userTwo.refresh_from_db()
        self.assertEqual(set(self.response.data.keys()), {
            'user',
            'username',
            'first_name',
            'last_name',
            'file',
            'location',
            'tel',
            'description',
            'working_hours',
            'type',
            'email',
            'created_at'
        })

    def test_empty_unpatched_fields_not_null(self):
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('profile-detail', kwargs={'pk': self.userOne.id})
        patch_data = {
            'first_name': 'anna_patched',
            'last_name': 'annaslastaname_patched'
        }
        self.response = self.client.patch(self.url, patch_data)
        data = self.response.data
        self.assertEqual(data['location'], "")
        self.assertEqual(data['tel'], "")
        self.assertEqual(data['description'], "")
        self.assertEqual(data['working_hours'], "")

    def test_readonly_patched_but_unchanged(self):
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('profile-detail', kwargs={'pk': self.userOne.id})
        patch_data = {
            'username': 'notannahahaha'
        }
        self.response = self.client.patch(self.url, patch_data)
        self.userOne.refresh_from_db()
        self.assertEqual(self.userOne.username, 'anna')


class PatchUserProfileFailTests(APITestCase):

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

    def test_patch_user_not_logged_return_401(self):
        self.url = reverse('profile-detail', kwargs={'pk': self.userTwo.id})
        patch_data = {
            'first_name': 'ben_first_name_patched',
            'last_name': 'ben_last_name_patched'
        }
        self.response = self.client.patch(self.url, patch_data)
        self.assertEqual(self.response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_patching_another_user_profile_return_403(self):
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('profile-detail', kwargs={'pk': self.userTwo.id})
        patch_data = {
            'first_name': 'ben_first_name_patched',
            'last_name': 'ben_last_name_patched'
        }
        self.response = self.client.patch(self.url, patch_data)
        self.assertEqual(self.response.status_code, status.HTTP_403_FORBIDDEN)

    def test_patching_data_invalid_return_400(self):
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('profile-detail', kwargs={'pk': self.userOne.id})
        patch_data = {
            'email': 'thisisnotandemail'
        }
        self.response = self.client.patch(self.url, patch_data)
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_patching_data_invalid_return_400(self):
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('profile-detail', kwargs={'pk': 9999})
        patch_data = {
            'email': 'email@email.email'
        }
        self.response = self.client.patch(self.url, patch_data)
        self.assertEqual(self.response.status_code, status.HTTP_404_NOT_FOUND)


class GetBusinessUsersSuccessTests(APITestCase):

    def setUp(self):
        business_users = [
            {'username': 'business_1', 'password': 'pw', 'type': 'business'},
            {'username': 'customer_1', 'password': 'pw', 'type': 'customer'},
            {'username': 'business_2', 'password': 'pw', 'type': 'business'},
            {'username': 'customer_2', 'password': 'pw', 'type': 'customer'},
            {'username': 'business_3', 'password': 'pw', 'type': 'business'},
            {'username': 'customer_3', 'password': 'pw', 'type': 'customer'},
            {'username': 'business_4', 'password': 'pw', 'type': 'business'},
            {'username': 'customer_4', 'password': 'pw', 'type': 'customer'},
        ]
        for user in business_users:
            User.objects.create_user(**user)
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='customer'
            )
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('business-profiles')
        self.response = self.client.get(self.url)

    def test_get_list_business_users_return_200(self):
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_only_business_users_returned(self):
        self.assertEqual(len(self.response.data), 4)
        returned_users = self.response.data
        for user in returned_users:
            self.assertEqual(user['type'], 'business')

    def test_only_ten_fields_business_response(self):
        self.assertEqual(len(self.response.data[0]), 10)
        self.assertEqual(set(self.response.data[0]), {
            'user',
            'username',
            'first_name',
            'last_name',
            'file',
            'location',
            'tel',
            'description',
            'working_hours',
            'type'
        })

    def test_empty_fields_in_list_not_null_business_response(self):
        self.assertEqual(self.response.data[0]['first_name'], "")
        self.assertEqual(self.response.data[0]['last_name'], "")
        self.assertEqual(self.response.data[0]['location'], "")
        self.assertEqual(self.response.data[0]['tel'], "")
        self.assertEqual(self.response.data[0]['description'], "")
        self.assertEqual(self.response.data[0]['working_hours'], "")


class GetBusinessUsersFailTests(APITestCase):

    def setUp(self):
        self.url = reverse('business-profiles')
        self.response = self.client.get(self.url)

    def test_user_not_logged_business_profiles_return_401(self):
        self.assertEqual(self.response.status_code, status.HTTP_401_UNAUTHORIZED)


class GetCustomerUsersSuccessTests(APITestCase):

    def setUp(self):
        pass

    def setUp(self):
        created_users = [
            {'username': 'business_1', 'password': 'pw', 'type': 'business'},
            {'username': 'customer_1', 'password': 'pw', 'type': 'customer'},
            {'username': 'business_2', 'password': 'pw', 'type': 'business'},
            {'username': 'customer_2', 'password': 'pw', 'type': 'customer'},
            {'username': 'business_3', 'password': 'pw', 'type': 'business'},
            {'username': 'customer_3', 'password': 'pw', 'type': 'customer'},
            {'username': 'business_4', 'password': 'pw', 'type': 'business'},
            {'username': 'customer_4', 'password': 'pw', 'type': 'customer'},
        ]
        for user in created_users:
            User.objects.create_user(**user)
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business'
            )
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('customer-profiles')
        self.response = self.client.get(self.url)

    def test_get_list_customer_users_return_200(self):
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_only_customer_users_returned(self):
        self.assertEqual(len(self.response.data), 4)
        returned_users = self.response.data
        for user in returned_users:
            self.assertEqual(user['type'], 'customer')

    def test_only_seven_fields_customer_response(self):
        self.assertEqual(len(self.response.data[0]), 7)
        self.assertEqual(set(self.response.data[0]), {
            'user',
            'username',
            'first_name',
            'last_name',
            'file',
            'uploaded_at',
            'type'
        })

    def test_empty_fields_in_list_not_null_customer_response(self):
        self.assertEqual(self.response.data[0]['first_name'], "")
        self.assertEqual(self.response.data[0]['last_name'], "")


class GetCustomerUsersFailTests(APITestCase):

    def setUp(self):
        self.url = reverse('customer-profiles')
        self.response = self.client.get(self.url)

    def test_user_not_logged_customer_profiles_return_401(self):
        self.assertEqual(self.response.status_code, status.HTTP_401_UNAUTHORIZED)