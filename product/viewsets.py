from rest_framework import viewsets
from rest_framework.permissions import SAFE_METHODS, BasePermission

from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer


class IsAdminOrReadOnly(BasePermission):
    """Keep the catalog public while restricting mutations to staff users."""

    def has_permission(self, request, view):
        return request.method in SAFE_METHODS or bool(
            request.user and request.user.is_staff
        )


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.order_by('id')
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.prefetch_related('category').order_by('id')
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly]
