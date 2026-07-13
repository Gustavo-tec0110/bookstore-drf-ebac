from django.urls import include, path
from rest_framework.routers import SimpleRouter

from .viewsets import CategoryViewSet, ProductViewSet


router = SimpleRouter()
router.register('product', ProductViewSet, basename='product')
router.register('category', CategoryViewSet, basename='category')

urlpatterns = [path('', include(router.urls))]
