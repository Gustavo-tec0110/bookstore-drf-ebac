from django.conf import settings
from django.db import models

from product.models import Product


class Order(models.Model):
    product = models.ManyToManyField(Product)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='orders',
    )

    def __str__(self):
        return f'Pedido {self.pk}'

# Create your models here.
