from rest_framework import viewsets

from .models import Order
from .serializers import OrderSerializer


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.select_related('user').prefetch_related(
        'product', 'product__category'
    ).order_by('id')
    serializer_class = OrderSerializer
