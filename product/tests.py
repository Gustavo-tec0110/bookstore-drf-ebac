from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase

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
        self.assertEqual(response.data['results'][0]['title'], 'Django')

    def test_rejects_catalog_mutation_from_anonymous_user(self):
        response = self.client.post(reverse('category-list'), {'title': 'Python'})

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertFalse(Category.objects.exists())

    def test_paginates_products_five_at_a_time(self):
        for number in range(6):
            Product.objects.create(title=f'Livro {number}', price=5000)

        response = self.client.get(reverse('product-list'))

        self.assertEqual(response.data['count'], 6)
        self.assertEqual(len(response.data['results']), 5)
        self.assertIsNotNone(response.data['next'])

    def test_creates_category(self):
        admin = get_user_model().objects.create_user(
            username='admin',
            password='senha-segura',
            is_staff=True,
        )
        self.client.force_authenticate(admin)

        response = self.client.post(reverse('category-list'), {'title': 'Python'})

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Category.objects.get().slug, 'python')


class TokenEndpointTests(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='gustavo',
            password='senha-segura',
        )

    def test_returns_token_for_valid_credentials(self):
        client = APIClient()

        response = client.post(
            reverse('api-token'),
            {'username': 'gustavo', 'password': 'senha-segura'},
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('token', response.data)

# Create your tests here.
