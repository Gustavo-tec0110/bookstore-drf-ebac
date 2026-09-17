from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from product.models import Product

from .serializers import OrderSerializer


class OrderSerializerTests(TestCase):
    def test_creates_order_and_calculates_total(self):
        user = get_user_model().objects.create_user(username='gustavo')
        product = Product.objects.create(title='Django', price=5000)
        serializer = OrderSerializer(
            data={'products_id': [product.pk]}
        )
        self.assertTrue(serializer.is_valid(), serializer.errors)
        order = serializer.save(user=user)
        self.assertEqual(OrderSerializer(order).data['total'], 5000)


class OrderViewSetTests(APITestCase):
    def setUp(self):
        self.authenticated_user = get_user_model().objects.create_user(
            username='usuario-autenticado'
        )
        token = Token.objects.create(user=self.authenticated_user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')

    def test_rejects_request_without_authentication(self):
        self.client.credentials()

        response = self.client.get(reverse('order-list'))

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_creates_order(self):
        other_user = get_user_model().objects.create_user(username='gustavo')
        product = Product.objects.create(title='Django', price=5000)

        response = self.client.post(
            reverse('order-list'),
            {'user': other_user.pk, 'products_id': [product.pk]},
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['total'], 5000)
        self.assertEqual(response.data['user'], self.authenticated_user.pk)

    def test_lists_only_orders_owned_by_authenticated_user(self):
        own_order = self.authenticated_user.orders.create()
        other_user = get_user_model().objects.create_user(username='outro-usuario')
        other_user.orders.create()

        response = self.client.get(reverse('order-list'))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)
        self.assertEqual(response.data['results'][0]['id'], own_order.pk)

# Create your tests here.
