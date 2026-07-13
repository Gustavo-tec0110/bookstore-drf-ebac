from django.contrib.auth import get_user_model
from django.test import TestCase

from product.models import Product

from .serializers import OrderSerializer


class OrderSerializerTests(TestCase):
    def test_creates_order_and_calculates_total(self):
        user = get_user_model().objects.create_user(username='gustavo')
        product = Product.objects.create(title='Django', price=5000)
        serializer = OrderSerializer(
            data={'user': user.pk, 'products_id': [product.pk]}
        )
        self.assertTrue(serializer.is_valid(), serializer.errors)
        order = serializer.save()
        self.assertEqual(OrderSerializer(order).data['total'], 5000)

# Create your tests here.
