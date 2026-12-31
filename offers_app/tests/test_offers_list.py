from django.test import TestCase
from rest_framework.test import APITestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework import status
from ..models import Offer, OfferDetails


User = get_user_model()


class GetOfferListSuccessTests(APITestCase):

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
        self.url = reverse('offers')
        self.response = self.client.get(self.url)

    def test_return_200(self):
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_response_is_paginated(self):
        self.assertEqual(
            set(self.response.data),
            {'count', 'next', 'previous', 'results'}
        )

    def test_response_contains_all_fiels(self):
        self.assertEqual(
            set(self.response.data['results'][0]),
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
                'user_details'
            }
        )

    def test_response_details_contains_id_url(self):
        self.assertEqual(
            set(self.response.data['results'][0]['details'][0]),
            {
                'id',
                'url'
            }
        )

    def test_response_returns_lowest_values_price_delivery(self):
        self.assertEqual(self.response.data['results'][0]['min_price'], '15.52')
        self.assertEqual(self.response.data['results'][0]['min_delivery_time'], 4)

    def test_response_contains_username_first_last_name(self):
        self.assertEqual(
        self.response.data['results'][0]['user_details'],
        {
            'first_name': self.userOne.first_name,
            'last_name': self.userOne.last_name,
            'username': self.userOne.username,
            }
            )

    def test_creator_id_returns_own_offers(self):
        userTwo = User.objects.create_user(
            username='user2',
            password='1234',
            type='business',
            first_name='user2',
            last_name='user2lastname'
            )
        offerTwo = Offer.objects.create(
            user=userTwo,
            title='title for offertwo',
            description='description for offertwo'
        )
        self.response = self.client.get(self.url, {'creator_id': self.userOne.id})
        for offer in self.response.data['results']:
            self.assertEqual(
                offer['user'],
                self.userOne.id
            )
        self.assertEqual(len(self.response.data['results']), 1)

    def test_returns_offers_with_price_above_minprice(self):
        userTwo = User.objects.create_user(
            username='user2',
            password='1234',
            type='business',
            first_name='user2',
            last_name='user2lastname'
            )
        offerTwo = Offer.objects.create(
            user=userTwo,
            title='title for offertwo',
            description='description for offertwo'
        )
        OfferDetails.objects.create(
            **{'offer_type': 'basic', 'price': 1.00, 'delivery_time_in_days': 152, 'title': 'a title is good to have', 'revisions': 8, 'features': ['a', 'b', 'c']},
            offer=offerTwo
            )
        self.response = self.client.get(self.url, {'min_price': 10})
        self.assertEqual(
                self.response.data['results'][0]['user'],
                self.userOne.id
            )
        self.assertEqual(len(self.response.data['results']), 1)

    def test_returns_offers_with_deliverytime_under_param(self):
        userTwo = User.objects.create_user(
            username='user2',
            password='1234',
            type='business',
            first_name='user2',
            last_name='user2lastname'
            )
        offerTwo = Offer.objects.create(
            user=userTwo,
            title='title for offertwo',
            description='description for offertwo'
        )
        OfferDetails.objects.create(
            **{'offer_type': 'basic', 'price': 1.00, 'delivery_time_in_days': 152, 'title': 'a title is good to have', 'revisions': 8, 'features': ['a', 'b', 'c']},
            offer=offerTwo
            )
        self.response = self.client.get(self.url, {'max_delivery_time': 10})
        self.assertEqual(
                self.response.data['results'][0]['user'],
                self.userOne.id
            )
        self.assertEqual(len(self.response.data['results']), 1)

    def test_returns_offers_ordered_price_ascending(self):
        userTwo = User.objects.create_user(
            username='user2',
            password='1234',
            type='business',
            first_name='user2',
            last_name='user2lastname'
            )
        offerTwo = Offer.objects.create(
            user=userTwo,
            title='title for offertwo',
            description='description for offertwo'
        )
        OfferDetails.objects.create(
            **{'offer_type': 'basic', 'price': 1.00, 'delivery_time_in_days': 152, 'title': 'a title is good to have', 'revisions': 8, 'features': ['a', 'b', 'c']},
            offer=offerTwo
            )
        self.response = self.client.get(self.url, {'ordering': 'min_price'})
        self.assertEqual(
            self.response.data['results'][0]['user'],
            userTwo.id
            )
        self.assertEqual(
            self.response.data['results'][1]['user'],
            self.userOne.id
            )
        self.assertEqual(len(self.response.data['results']), 2)

    def test_returns_offers_ordered_updated_descending(self):
        userTwo = User.objects.create_user(
            username='user2',
            password='1234',
            type='business',
            first_name='user2',
            last_name='user2lastname'
            )
        offerTwo = Offer.objects.create(
            user=userTwo,
            title='title for offertwo',
            description='description for offertwo'
        )
        OfferDetails.objects.create(
            **{'offer_type': 'basic', 'price': 1.00, 'delivery_time_in_days': 152, 'title': 'a title is good to have', 'revisions': 8, 'features': ['a', 'b', 'c']},
            offer=offerTwo
            )
        self.response = self.client.get(self.url, {'ordering': '-updated_at'})
        self.assertEqual(
            self.response.data['results'][0]['user'],
            userTwo.id
            )
        self.assertEqual(
            self.response.data['results'][1]['user'],
            self.userOne.id
            )
        self.assertEqual(len(self.response.data['results']), 2)

    def test_returns_offers_with_search_term_title(self):
        userTwo = User.objects.create_user(
            username='user2',
            password='1234',
            type='business',
            first_name='user2',
            last_name='user2lastname'
            )
        offerTwo = Offer.objects.create(
            user=userTwo,
            title='this is a trampoline',
            description='description for offertwo'
        )
        OfferDetails.objects.create(
            **{'offer_type': 'basic', 'price': 1.00, 'delivery_time_in_days': 152, 'title': 'a title is good to have', 'revisions': 8, 'features': ['a', 'b', 'c']},
            offer=offerTwo
            )
        self.response = self.client.get(self.url, {'search': 'trampoline'})
        self.assertEqual(
            self.response.data['results'][0]['user'],
            userTwo.id
            )
        self.assertEqual(len(self.response.data['results']), 1)

    def test_returns_offers_with_search_term_description(self):
        userTwo = User.objects.create_user(
            username='user2',
            password='1234',
            type='business',
            first_name='user2',
            last_name='user2lastname'
            )
        offerTwo = Offer.objects.create(
            user=userTwo,
            title='this is a title',
            description='description for trampoline offer'
        )
        OfferDetails.objects.create(
            **{'offer_type': 'basic', 'price': 1.00, 'delivery_time_in_days': 152, 'title': 'a title is good to have', 'revisions': 8, 'features': ['a', 'b', 'c']},
            offer=offerTwo
            )
        self.response = self.client.get(self.url, {'search': 'trampoline'})
        self.assertEqual(
            self.response.data['results'][0]['user'],
            userTwo.id
            )
        self.assertEqual(len(self.response.data['results']), 1)

    def test_returns_only_one_offer_for_pagesizeone(self):
        userTwo = User.objects.create_user(
            username='user2',
            password='1234',
            type='business',
            first_name='user2',
            last_name='user2lastname'
            )
        offerTwo = Offer.objects.create(
            user=userTwo,
            title='this is a title',
            description='description for trampoline offer'
        )
        OfferDetails.objects.create(
            **{'offer_type': 'basic', 'price': 1.00, 'delivery_time_in_days': 152, 'title': 'a title is good to have', 'revisions': 8, 'features': ['a', 'b', 'c']},
            offer=offerTwo
            )
        self.response = self.client.get(self.url, {'page_size': 1})
        self.assertEqual(len(self.response.data['results']), 1)
        self.assertEqual(self.response.data['count'], 2)


class GetOfferListFailTests(APITestCase):

    def test_invalid_parameter_return_400(self):
        self.url = reverse('offers')
        self.response = self.client.get(self.url, {'min_price': 'xxx'})
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)


class CreateOfferSuccessTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('offers')
        self.data = {
            'title':'this is the title',
            'description':'this is the description',
            'details':[
                {'offer_type': 'basic', 'price': 15.52, 'delivery_time_in_days': 4, 'title': 'a title is good to have', 'revisions': 2, 'features': ['a', 'b', 'c']},
                {'offer_type': 'standard', 'price': 56.24, 'delivery_time_in_days': 5, 'title': 'a title is good to have 2', 'revisions': 5, 'features': ['d', 'e', 'f']},
                {'offer_type': 'premium', 'price': 69.00, 'delivery_time_in_days': 12, 'title': 'a title is good to have3 ', 'revisions': 6, 'features': ['g', 'h']}
                ]
            }
        self.response = self.client.post(self.url, self.data, format='json')

    def test_create_offer_return_201(self):
        self.assertEqual(self.response.status_code, status.HTTP_201_CREATED)

    def test_offer_and_details_saved_in_db(self):
        self.assertEqual(Offer.objects.count(), 1)
        self.assertEqual(OfferDetails.objects.count(), 3)

    def test_created_offer_assigned_loggedin_user(self):
        offer = Offer.objects.first()
        self.assertEqual(offer.user, self.userOne)

    def test_response_contains_all_fiels(self):
        self.assertEqual(
            set(self.response.data),
            {
                'id',
                'title',
                'image',
                'description',
                'details',
            }
        )

    def test_details_have_id_and_fields(self):
        self.assertEqual(len(self.response.data['details']), 3)
        self.assertEqual(
            set(self.response.data['details'][0]),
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


class CreateOfferFailTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.client.force_authenticate(user=self.userOne)
        self.url = reverse('offers')

    def test_offer_doesnt_have_3_details_return_400(self):
        self.data = {
            'title':'this is the title',
            'description':'this is the description',
            'details':[
                {'offer_type': 'basic', 'price': 15.52, 'delivery_time_in_days': 4, 'title': 'a title is good to have', 'revisions': 2, 'features': ['a', 'b', 'c']},
                {'offer_type': 'standard', 'price': 56.24, 'delivery_time_in_days': 5, 'title': 'a title is good to have 2', 'revisions': 5, 'features': ['d', 'e', 'f']},
                ]
                }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_invalid_data_return_400(self):
        self.data = {
            'title':'this is the title',
            'description':'this is the description',
            'details':[
                {'offer_type': 'basic', 'price': 15.52, 'delivery_time_in_days': 4, 'title': 'a title is good to have', 'revisions': 2, 'features': ['a', 'b', 'c']},
                {'offer_type': 'standard', 'price': 56.24, 'delivery_time_in_days': 5, 'title': 'a title is good to have 2', 'revisions': 5, 'features': ['d', 'e', 'f']},
                {'price': 56.24, 'title': 'a title is good to have 2', 'revisions': 5},
                ]
                }
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_user_not_loggedin_return_401(self):
        self.data = {
            'title':'this is the title',
            'description':'this is the description',
            'details':[
                {'offer_type': 'basic', 'price': 15.52, 'delivery_time_in_days': 4, 'title': 'a title is good to have', 'revisions': 2, 'features': ['a', 'b', 'c']},
                {'offer_type': 'standard', 'price': 56.24, 'delivery_time_in_days': 5, 'title': 'a title is good to have 2', 'revisions': 5, 'features': ['d', 'e', 'f']},
                {'offer_type': 'premium', 'price': 6.24, 'delivery_time_in_days': 15, 'title': 'a title is good to have 2', 'revisions': 9, 'features': ['d', 'e', 'f']},
                ]
                }
        self.client.force_authenticate(user=None)
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_user_is_customer_return_403(self):
        self.userTwo = User.objects.create_user(
            username='benji',
            password='1234',
            type='customer',
            first_name='benji',
            last_name='benjslastname'
            )
        self.data = {
            'title':'this is the title',
            'description':'this is the description',
            'details':[
                {'offer_type': 'basic', 'price': 15.52, 'delivery_time_in_days': 4, 'title': 'a title is good to have', 'revisions': 2, 'features': ['a', 'b', 'c']},
                {'offer_type': 'standard', 'price': 56.24, 'delivery_time_in_days': 5, 'title': 'a title is good to have 2', 'revisions': 5, 'features': ['d', 'e', 'f']},
                {'offer_type': 'premium', 'price': 6.24, 'delivery_time_in_days': 15, 'title': 'a title is good to have 2', 'revisions': 9, 'features': ['d', 'e', 'f']},
                ]
                }
        self.client.force_authenticate(user=self.userTwo)
        self.response = self.client.post(self.url, self.data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_403_FORBIDDEN)
