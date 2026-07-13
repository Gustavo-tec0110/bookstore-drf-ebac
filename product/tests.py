from django.test import TestCase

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

# Create your tests here.
