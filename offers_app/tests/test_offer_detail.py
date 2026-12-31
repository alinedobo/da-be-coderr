from django.test import TestCase
from rest_framework.test import APITestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework import status
from ..models import Offer, OfferDetails


User = get_user_model()


class IndividualOfferSuccessTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.client.force_authenticate(user=self.userOne)
        self.offerOne = Offer.objects.create(
            user=self.userOne,
            title='title for offerOne',
            description='description for offerOne'
        )
        offer_details = [
            {'offer_type': 'basic', 'price': 15.52, 'delivery_time_in_days': 4, 'title': 'a title is good to have', 'revisions': 2, 'features': ['a', 'b', 'c']},
            {'offer_type': 'standard', 'price': 56.24, 'delivery_time_in_days': 5, 'title': 'a title is good to have 2', 'revisions': 5, 'features': ['d', 'e', 'f']},
            {'offer_type': 'premium', 'price': 69.00, 'delivery_time_in_days': 12, 'title': 'a title is good to have3 ', 'revisions': 6, 'features': ['g', 'h']}
        ]
        for detail in offer_details:
            OfferDetails.objects.create(**detail, offer=self.offerOne)
        self.url = reverse('offer-detail', kwargs={'pk':self.offerOne.id})
        self.response = self.client.get(self.url)

    def test_return_200(self):
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_response_contains_all_fiels(self):
        self.assertEqual(
            set(self.response.data),
            {
                'id',
                'user',
                'title',
                'image',
                'description',
                'created_at',
                'updated_at',
                'details',
                'min_price',
                'min_delivery_time',
            }
        )

    def test_details_contains_id_url(self):
        detail = self.response.data['details'][0]
        self.assertEqual(
            detail,
            {
                'id': detail['id'],
                'url': f"http://testserver/api/offerdetails/{detail['id']}/",
            }
        )

    def test_response_returns_lowest_values_price_delivery(self):
        self.assertEqual(self.response.data['min_price'], '15.52')
        self.assertEqual(self.response.data['min_delivery_time'], 4)


class IndividualOfferFailTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.offerOne = Offer.objects.create(
            user=self.userOne,
            title='title for offerOne',
            description='description for offerOne'
        )
        offer_details = [
            {'offer_type': 'basic', 'price': 15.52, 'delivery_time_in_days': 4, 'title': 'a title is good to have', 'revisions': 2, 'features': ['a', 'b', 'c']},
            {'offer_type': 'standard', 'price': 56.24, 'delivery_time_in_days': 5, 'title': 'a title is good to have 2', 'revisions': 5, 'features': ['d', 'e', 'f']},
            {'offer_type': 'premium', 'price': 69.00, 'delivery_time_in_days': 12, 'title': 'a title is good to have3 ', 'revisions': 6, 'features': ['g', 'h']}
        ]
        for detail in offer_details:
            OfferDetails.objects.create(**detail, offer=self.offerOne)
        self.url = reverse('offer-detail', kwargs={'pk':self.offerOne.id})
        self.response = self.client.get(self.url)

    def test_user_not_logged_in_return_401(self):
        self.assertEqual(self.response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_id_not_in_db_return_404(self):
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('offer-detail', kwargs={'pk':9999})
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_404_NOT_FOUND)


class DeleteIndividualOfferSuccessTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.offerOne = Offer.objects.create(
            user=self.userOne,
            title='title for offerOne',
            description='description for offerOne'
        )
        offer_details = [
            {'offer_type': 'basic', 'price': 15.52, 'delivery_time_in_days': 4, 'title': 'a title is good to have', 'revisions': 2, 'features': ['a', 'b', 'c']},
            {'offer_type': 'standard', 'price': 56.24, 'delivery_time_in_days': 5, 'title': 'a title is good to have 2', 'revisions': 5, 'features': ['d', 'e', 'f']},
            {'offer_type': 'premium', 'price': 69.00, 'delivery_time_in_days': 12, 'title': 'a title is good to have3 ', 'revisions': 6, 'features': ['g', 'h']}
        ]
        for detail in offer_details:
            OfferDetails.objects.create(**detail, offer=self.offerOne)
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('offer-detail', kwargs={'pk':self.offerOne.id})
        self.response = self.client.delete(self.url)

    def test_offer_deleted_return_204(self):
        self.assertEqual(self.response.status_code, status.HTTP_204_NO_CONTENT)

    def test_offer_deleted_from_db(self):
        self.assertEqual(Offer.objects.count(), 0)
        self.assertEqual(OfferDetails.objects.count(), 0)


class DeleteIndividualOfferFailTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.offerOne = Offer.objects.create(
            user=self.userOne,
            title='title for offerOne',
            description='description for offerOne'
        )
        offer_details = [
            {'offer_type': 'basic', 'price': 15.52, 'delivery_time_in_days': 4, 'title': 'a title is good to have', 'revisions': 2, 'features': ['a', 'b', 'c']},
            {'offer_type': 'standard', 'price': 56.24, 'delivery_time_in_days': 5, 'title': 'a title is good to have 2', 'revisions': 5, 'features': ['d', 'e', 'f']},
            {'offer_type': 'premium', 'price': 69.00, 'delivery_time_in_days': 12, 'title': 'a title is good to have3 ', 'revisions': 6, 'features': ['g', 'h']}
        ]
        for detail in offer_details:
            OfferDetails.objects.create(**detail, offer=self.offerOne)
        self.url = reverse('offer-detail', kwargs={'pk':self.offerOne.id})

    def test_user_not_loggedin_return_401(self):
        self.response = self.client.delete(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_loggedin_user_not_creator_return_403(self):
        self.userTwo = User.objects.create_user(
            username='benji',
            password='1234',
            type='business',
            first_name='benji',
            last_name='hahekzahe'
            )
        self.client.force_authenticate(user=self.userTwo)
        self.response = self.client.delete(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_403_FORBIDDEN)

    def test_offer_id_not_in_db_return_404(self):
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('offer-detail', kwargs={'pk':9999})
        self.response = self.client.delete(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_404_NOT_FOUND)


class GetOfferDetailSuccessTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.client.force_authenticate(user=self.userOne)
        self.offerOne = Offer.objects.create(
            user=self.userOne,
            title='title for offerOne',
            description='description for offerOne'
        )
        self.detailOne = OfferDetails.objects.create(**{
            'offer_type': 'basic',
            'price': 15.52,
            'delivery_time_in_days': 4,
            'title': 'a title is good to have',
            'revisions': 2,
            'features': ['a', 'b', 'c']
            },
            offer=self.offerOne)
        self.url = reverse('offerdetails-detail', kwargs={'pk':self.detailOne.id})
        self.response = self.client.get(self.url)

    def test_user_loggedin_return_200(self):
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_response_contains_all_seven_fields(self):
        self.assertEqual(
            set(self.response.data),
            {
                'id',
                'title',
                'revisions',
                'delivery_time_in_days',
                'price',
                'features',
                'offer_type',
            }
        )

    def test_response_all_seven_fields_right_value(self):
        self.assertEqual(self.response.data['id'], self.detailOne.id)
        self.assertEqual(self.response.data['title'], self.detailOne.title)
        self.assertEqual(self.response.data['revisions'], self.detailOne.revisions)
        self.assertEqual(self.response.data['delivery_time_in_days'], self.detailOne.delivery_time_in_days)
        self.assertEqual(self.response.data['price'], '15.52')
        self.assertEqual(self.response.data['features'], self.detailOne.features)
        self.assertEqual(self.response.data['offer_type'], self.detailOne.offer_type)


class GetOfferDetailFailTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.offerOne = Offer.objects.create(
            user=self.userOne,
            title='title for offerOne',
            description='description for offerOne'
        )
        self.detailOne = OfferDetails.objects.create(**{
            'offer_type': 'basic',
            'price': 15.52,
            'delivery_time_in_days': 4,
            'title': 'a title is good to have',
            'revisions': 2,
            'features': ['a', 'b', 'c']
            },
            offer=self.offerOne)

    def test_user_not_loggedin_return_401(self):
        self.url = reverse('offerdetails-detail', kwargs={'pk':self.detailOne.id})
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_offer_detail_not_in_db_return_404(self):
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('offerdetails-detail', kwargs={'pk':9999})
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_404_NOT_FOUND)
