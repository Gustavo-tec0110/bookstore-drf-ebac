from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer


class ProductSerializerTests(TestCase):
    def test_creates_category_with_automatic_slug(self):
        serializer = CategorySerializer(data={'title': 'Livros de Python'})
        self.assertTrue(serializer.is_valid(), serializer.errors)
        category = serializer.save()
        self.assertEqual(category.slug, 'livros-de-python')

    def test_creates_product_with_categories(self):
        category = Category.objects.create(title='Programação')
        serializer = ProductSerializer(
            data={'title': 'Django', 'price': 5000, 'categories_id': [category.pk]}
        )
        self.assertTrue(serializer.is_valid(), serializer.errors)
        product = serializer.save()
        self.assertEqual(list(product.category.all()), [category])


class ProductViewSetTests(APITestCase):
    def test_lists_products(self):
        Product.objects.create(title='Django', price=5000)

        response = self.client.get(reverse('product-list'))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]['title'], 'Django')

    def test_creates_category(self):
        response = self.client.post(reverse('category-list'), {'title': 'Python'})

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Category.objects.get().slug, 'python')

# Create your tests here.
