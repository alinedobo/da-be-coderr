from django.test import TestCase
from rest_framework.test import APITestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework import status
from ..models import Order
from offers_app.models import Offer, OfferDetails


User = get_user_model()


class BusinessUserInProgressOrderCountSuccessTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.userTwo = User.objects.create_user(
            username='ben',
            password='1234',
            type='customer',
            first_name='ben',
            last_name='benslastname'
        )
        self.client.force_authenticate(user=self.userTwo)
        self.url = reverse('order-count-business', kwargs={'business_user_id': self.userOne.id})
        self.response = self.client.get(self.url)

    def test_return_200(self):
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_order_count_only_businessuser_orders_in_progress(self):
        self.userThree = User.objects.create_user(
            username='carlito',
            password='1234',
            type='business',
            first_name='carl',
            last_name='carlslastname'
            )
        self.orderOne = Order.objects.create(
            business_user=self.userOne,
            customer_user=self.userTwo,
            title='title for orderOne',
            revisions=1,
            delivery_time_in_days=1,
            price=10.00,
            features=['a'],
            offer_type='basic',
            status='in_progress'
        )
        self.orderTwo = Order.objects.create(
            business_user=self.userOne,
            customer_user=self.userTwo,
            title='title for offerOne',
            revisions=1,
            delivery_time_in_days=1,
            price=10.00,
            features=['a'],
            offer_type='basic',
            status='completed'
        )
        self.orderThree = Order.objects.create(
            business_user=self.userOne,
            customer_user=self.userTwo,
            title='title for offerOne',
            revisions=1,
            delivery_time_in_days=1,
            price=10.00,
            features=['a'],
            offer_type='basic',
            status='in_progress'
        )
        self.orderFour = Order.objects.create(
            business_user=self.userThree,
            customer_user=self.userTwo,
            title='title for offerOne',
            revisions=1,
            delivery_time_in_days=1,
            price=10.00,
            features=['a'],
            offer_type='basic',
            status='in_progress'
        )
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.data['order_count'], 2)


class BusinessUserOrderInProgressCountFailTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.userTwo = User.objects.create_user(
            username='ben',
            password='1234',
            type='customer',
            first_name='ben',
            last_name='benslastname'
        )

    def test_user_not_loggedin_return_401(self):
        self.url = reverse('order-count-business', kwargs={'business_user_id': self.userOne.id})
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_user_id_doenst_exist_return_404(self):
        self.client.force_authenticate(user=self.userTwo)
        self.url = reverse('order-count-business', kwargs={'business_user_id': 9999})
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_404_NOT_FOUND)

    def test_user_is_customer_return_404(self):
        self.client.force_authenticate(user=self.userTwo)
        self.url = reverse('order-count-business', kwargs={'business_user_id': self.userTwo.id})
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_404_NOT_FOUND)


class BusinessUserCompletedOrderCountSuccessTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.userTwo = User.objects.create_user(
            username='ben',
            password='1234',
            type='customer',
            first_name='ben',
            last_name='benslastname'
        )
        self.client.force_authenticate(user=self.userTwo)
        self.url = reverse('completed-order-count', kwargs={'business_user_id': self.userOne.id})
        self.response = self.client.get(self.url)

    def test_return_200(self):
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_order_count_only_businessuser_orders_completed(self):
        self.userThree = User.objects.create_user(
            username='carlito',
            password='1234',
            type='business',
            first_name='carl',
            last_name='carlslastname'
            )
        self.orderOne = Order.objects.create(
            business_user=self.userOne,
            customer_user=self.userTwo,
            title='title for orderOne',
            revisions=1,
            delivery_time_in_days=1,
            price=10.00,
            features=['a'],
            offer_type='basic',
            status='in_progress'
        )
        self.orderTwo = Order.objects.create(
            business_user=self.userOne,
            customer_user=self.userTwo,
            title='title for offerOne',
            revisions=1,
            delivery_time_in_days=1,
            price=10.00,
            features=['a'],
            offer_type='basic',
            status='completed'
        )
        self.orderThree = Order.objects.create(
            business_user=self.userOne,
            customer_user=self.userTwo,
            title='title for offerOne',
            revisions=1,
            delivery_time_in_days=1,
            price=10.00,
            features=['a'],
            offer_type='basic',
            status='completed'
        )
        self.orderFour = Order.objects.create(
            business_user=self.userThree,
            customer_user=self.userTwo,
            title='title for offerOne',
            revisions=1,
            delivery_time_in_days=1,
            price=10.00,
            features=['a'],
            offer_type='basic',
            status='completed'
        )
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.data['completed_order_count'], 2)


class BusinessUserOrderCompletedCountFailTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.userTwo = User.objects.create_user(
            username='ben',
            password='1234',
            type='customer',
            first_name='ben',
            last_name='benslastname'
        )

    def test_user_not_loggedin_return_401(self):
        self.url = reverse('completed-order-count', kwargs={'business_user_id': self.userOne.id})
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_user_id_doenst_exist_return_404(self):
        self.client.force_authenticate(user=self.userTwo)
        self.url = reverse('completed-order-count', kwargs={'business_user_id': 9999})
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_404_NOT_FOUND)

    def test_user_is_customer_return_404(self):
        self.client.force_authenticate(user=self.userTwo)
        self.url = reverse('completed-order-count', kwargs={'business_user_id': self.userTwo.id})
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_404_NOT_FOUND)


class GetOrdersLoggedInUserSuccessTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.userTwo = User.objects.create_user(
            username='ben',
            password='1234',
            type='customer',
            first_name='ben',
            last_name='benslastname'
        )
        self.userThree = User.objects.create_user(
            username='carlito',
            password='1234',
            type='business',
            first_name='carl',
            last_name='carlslastname'
            )
        self.userFour = User.objects.create_user(
            username='Dana',
            password='1234',
            type='customer',
            first_name='dana',
            last_name='danana'
            )
        self.orderOne = Order.objects.create(
            business_user=self.userOne,
            customer_user=self.userTwo,
            title='title for orderOne',
            revisions=1,
            delivery_time_in_days=1,
            price=10.00,
            features=['a'],
            offer_type='basic',
            status='in_progress'
        )
        self.orderTwo = Order.objects.create(
            business_user=self.userOne,
            customer_user=self.userTwo,
            title='title for offerOne',
            revisions=1,
            delivery_time_in_days=1,
            price=10.00,
            features=['a'],
            offer_type='basic',
            status='completed'
        )
        self.orderThree = Order.objects.create(
            business_user=self.userThree,
            customer_user=self.userTwo,
            title='title for offerOne',
            revisions=1,
            delivery_time_in_days=1,
            price=10.00,
            features=['a'],
            offer_type='basic',
            status='in_progress'
        )
        self.orderFour = Order.objects.create(
            business_user=self.userOne,
            customer_user=self.userTwo,
            title='title for offerOne',
            revisions=1,
            delivery_time_in_days=1,
            price=10.00,
            features=['a'],
            offer_type='basic',
            status='in_progress'
        )
        self.orderFive = Order.objects.create(
            business_user=self.userThree,
            customer_user=self.userFour,
            title='title for offerOne',
            revisions=1,
            delivery_time_in_days=1,
            price=10.00,
            features=['a'],
            offer_type='basic',
            status='in_progress'
        )
        self.url = reverse('orders')

    def test_user_logged_in_return_200(self):
        self.client.force_authenticate(user=self.userOne)
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_userOne_sees_their_orders(self):
        self.client.force_authenticate(user=self.userOne)
        self.response = self.client.get(self.url)
        self.assertEqual(len(self.response.data), 3)
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_userTwo_sees_their_orders(self):
        self.client.force_authenticate(user=self.userTwo)
        self.response = self.client.get(self.url)
        self.assertEqual(len(self.response.data), 4)
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_response_unpaginated_list(self):
        self.client.force_authenticate(user=self.userOne)
        self.response = self.client.get(self.url)
        self.assertIsInstance(self.response.data, list)

    def test_response_contains_all_twelve_fiels(self):
        self.client.force_authenticate(user=self.userOne)
        self.response = self.client.get(self.url)
        self.assertEqual(
            set(self.response.data[0]),
            {
                'id',
                'customer_user',
                'business_user',
                'title',
                'revisions',
                'delivery_time_in_days',
                'price',
                'features',
                'offer_type',
                'status',
                'created_at',
                'updated_at'
            }
        )

    def test_user_without_orders_gets_200(self):
        self.newUser = User.objects.create_user(
            username='new',
            password='1234',
            type='customer',
            first_name='new',
            last_name='noorders'
            )
        self.client.force_authenticate(user=self.newUser)
        self.response = self.client.get(self.url)
        self.assertIsInstance(self.response.data, list)
        self.assertEqual(len(self.response.data), 0)
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)


class GetOrdersLoggedInUserFailTests(APITestCase):

    def test_user_not_logged_in_return_401(self):
        self.url = reverse('orders')
        self.response = self.client.get(self.url)
        self.assertEqual(self.response.status_code, status.HTTP_401_UNAUTHORIZED)


class CreateOrderFromOfferDetailSuccessTests(APITestCase):

    def setUp(self):
        self.url = reverse('orders')
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.userTwo = User.objects.create_user(
            username='ben',
            password='1234',
            type='customer',
            first_name='ben',
            last_name='benslastname'
        )
        self.offerOne = Offer.objects.create(
            user=self.userOne,
            title='title for offerOne',
            description='description for offerOne'
        )
        self.offerDetailOne = OfferDetails.objects.create(**{
            'offer_type': 'basic',
            'price': 15.52,
            'delivery_time_in_days': 4,
            'title': 'a title is good to have',
            'revisions': 2,
            'features': ['a', 'b', 'c']},
            offer=self.offerOne)
        self.client.force_authenticate(user=self.userTwo)
        data = {'offer_detail_id': self.offerDetailOne.id}
        self.response = self.client.post(self.url, data, format='json')

    def test_user_logged_in_return_201(self):
        self.assertEqual(self.response.status_code, status.HTTP_201_CREATED)

    def test_new_order_saved_in_db(self):
        self.assertEqual(Order.objects.count(), 1)

    def test_all_twelve_fields_in_response(self):
        self.assertEqual(
            set(self.response.data),
            {
            'id',
            'customer_user',
            'business_user',
            'title',
            'revisions',
            'delivery_time_in_days',
            'price',
            'features',
            'offer_type',
            'status',
            'created_at',
            'updated_at',
            }
        )

    def test_customer_user_is_loggedin_user(self):
        self.assertEqual(self.response.data['customer_user'], self.userTwo.id)

    def test_business_user_is_offer_creator_user(self):
        self.assertEqual(self.response.data['business_user'], self.userOne.id)

    def test_order_fields_same_value_offer_fields(self):
        self.assertEqual(self.response.data['title'], self.offerDetailOne.title)
        self.assertEqual(self.response.data['revisions'], self.offerDetailOne.revisions)
        self.assertEqual(self.response.data['delivery_time_in_days'], self.offerDetailOne.delivery_time_in_days)
        self.assertEqual(self.response.data['price'], '15.52')
        self.assertEqual(self.response.data['features'], self.offerDetailOne.features)
        self.assertEqual(self.response.data['offer_type'], self.offerDetailOne.offer_type)

    def test_status_new_order_inprogress(self):
        self.assertEqual(self.response.data['status'], 'in_progress')


class CreateOrderFromOfferDetailFailTests(APITestCase):

    def setUp(self):
        self.url = reverse('orders')
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.userTwo = User.objects.create_user(
            username='ben',
            password='1234',
            type='customer',
            first_name='ben',
            last_name='benslastname'
        )
        self.offerOne = Offer.objects.create(
            user=self.userOne,
            title='title for offerOne',
            description='description for offerOne'
        )
        self.offerDetailOne = OfferDetails.objects.create(**{
            'offer_type': 'basic',
            'price': 15.52,
            'delivery_time_in_days': 4,
            'title': 'a title is good to have',
            'revisions': 2,
            'features': ['a', 'b', 'c']},
            offer=self.offerOne)

    def test_user_not_loggedin_return_401(self):
        data = {'offer_detail_id': self.offerDetailOne.id}
        self.response = self.client.post(self.url, data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_loggedin_user_business_user_return_403(self):
        data = {'offer_detail_id': self.offerDetailOne.id}
        self.client.force_authenticate(user=self.userOne)
        self.response = self.client.post(self.url, data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_403_FORBIDDEN)

    def test_offer_detail_nan_return_400(self):
        data = {'offer_detail_id': 'kzehz'}
        self.client.force_authenticate(user=self.userTwo)
        self.response = self.client.post(self.url, data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_offer_detail_missing_return_400(self):
        data = {}
        self.client.force_authenticate(user=self.userTwo)
        self.response = self.client.post(self.url, data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_offer_detail_does_not_exist_return_404(self):
        data = {'offer_detail_id': 9999}
        self.client.force_authenticate(user=self.userTwo)
        self.response = self.client.post(self.url, data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_404_NOT_FOUND)


class PatchingStatusExistingOrderSuccessTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.userTwo = User.objects.create_user(
            username='ben',
            password='1234',
            type='customer',
            first_name='ben',
            last_name='benslastname'
        )
        self.orderOne = Order.objects.create(
            business_user=self.userOne,
            customer_user=self.userTwo,
            title='title for order',
            revisions=3,
            delivery_time_in_days=5,
            price=14.65,
            features=[],
            offer_type='basic',
        )
        self.initial_updated_at = self.orderOne.updated_at
        data = {'status':'completed'}
        self.url = reverse('order-detail', kwargs={'pk':self.orderOne.id})
        self.client.force_authenticate(user=self.userOne)
        self.response = self.client.patch(self.url, data, format='json')

    def test_status_patched_return_200(self):
        self.assertEqual(self.response.status_code, status.HTTP_200_OK)

    def test_all_twelve_fields_in_response(self):
        self.assertEqual(
            set(self.response.data),
            {
            'id',
            'customer_user',
            'business_user',
            'title',
            'revisions',
            'delivery_time_in_days',
            'price',
            'features',
            'offer_type',
            'status',
            'created_at',
            'updated_at',
            }
        )

    def test_response_fields_have_correct_values(self):
        self.assertEqual(self.response.data['business_user'], self.userOne.id)
        self.assertEqual(self.response.data['customer_user'], self.userTwo.id)
        self.assertEqual(self.response.data['title'], self.orderOne.title)
        self.assertEqual(self.response.data['revisions'], self.orderOne.revisions)
        self.assertEqual(self.response.data['delivery_time_in_days'], self.orderOne.delivery_time_in_days)
        self.assertEqual(self.response.data['price'], '14.65')
        self.assertEqual(self.response.data['features'], self.orderOne.features)
        self.assertEqual(self.response.data['offer_type'], self.orderOne.offer_type)
        self.assertEqual(self.response.data['status'], 'completed')

    def test_updatedat_has_new_value(self):
        self.orderOne.refresh_from_db()
        self.assertLess(self.initial_updated_at, self.orderOne.updated_at)


class PatchingStatusExistingOrderFailTests(APITestCase):

    def setUp(self):
        self.userOne = User.objects.create_user(
            username='anna',
            password='1234',
            type='business',
            first_name='anna',
            last_name='annaslastname'
            )
        self.userTwo = User.objects.create_user(
            username='ben',
            password='1234',
            type='customer',
            first_name='ben',
            last_name='benslastname'
        )
        self.orderOne = Order.objects.create(
            business_user=self.userOne,
            customer_user=self.userTwo,
            title='title for order',
            revisions=3,
            delivery_time_in_days=5,
            price=14.65,
            features=[],
            offer_type='basic',
        )
        self.url = reverse('order-detail', kwargs={'pk':self.orderOne.id})

    def test_user_not_loggedin_return_401(self):
        self.client.force_authenticate(user=None)
        data = {'status':'completed'}
        self.response = self.client.patch(self.url, data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_request_user_is_customer_return_403(self):
        self.client.force_authenticate(user=self.userTwo)
        data = {'status':'completed'}
        self.response = self.client.patch(self.url, data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_403_FORBIDDEN)

    def test_business_user_loggedin_not_order_owner_return_403(self):
        self.userThree = User.objects.create_user(
            username='carliot',
            password='1234',
            type='business',
            first_name='carlito',
            last_name='balbalbla'
        )
        self.client.force_authenticate(user=self.userThree)
        data = {'status':'completed'}
        self.response = self.client.patch(self.url, data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_403_FORBIDDEN)

    def test_order_does_not_exist_return_404(self):
        self.client.force_authenticate(user=self.userOne)
        data = {'status':'completed'}
        self.url = reverse('order-detail', kwargs={'pk':9999})
        self.response = self.client.patch(self.url, data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_404_NOT_FOUND)

    def test_status_not_valid_return_400(self):
        self.client.force_authenticate(user=self.userOne)
        data = {'status':'still not done'}
        self.response = self.client.patch(self.url, data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_unauthorised_field_in_request_return_400(self):
        self.client.force_authenticate(user=self.userOne)
        data = {'status':'completed', 'title':'new title'}
        self.response = self.client.patch(self.url, data, format='json')
        self.assertEqual(self.response.status_code, status.HTTP_400_BAD_REQUEST)