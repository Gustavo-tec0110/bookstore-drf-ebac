from rest_framework import serializers

from product.models import Product
from product.serializers import ProductSerializer

from .models import Order


class OrderSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True, many=True)
    products_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        source='product',
        write_only=True,
        many=True,
    )
    total = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ['id', 'product', 'total', 'user', 'products_id']
        read_only_fields = ['user']

    def get_total(self, instance):
        return sum(product.price or 0 for product in instance.product.all())
