from django.contrib.auth import get_user_model
from django.db import models

# Create your models here.

User = get_user_model()

class ProductType(models.Model):
    name = models.CharField(max_length=1000)

    class Meta:
        db_table = 'product_type'

    def __str__(self):
        return self.name

class Manufacturer(models.Model):
    name = models.CharField(max_length=1000)

    class Meta:
        db_table  = 'manufacturer'

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=1000)
    price = models.IntegerField()
    stock = models.IntegerField()
    product_type = models.ForeignKey(
        ProductType,
        on_delete=models.CASCADE,
        related_name = 'products',
    )
    manufacturer = models.ForeignKey(
        Manufacturer,
        on_delete = models.CASCADE,
        related_name = 'products',
    )

    class Meta:
        db_table = 'product'

    def __str__(self):
        return self.name

class ProductPicture(models.Model):
    picture = models.FileField(upload_to='product_pictures/')
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='pictures',
    )
    order = models.PositiveIntegerField()

    class Meta:
        db_table = 'product_picture'
        ordering = ['order']

    def __str__(self):
        return f'{self.product.name} - Picture {self.order}'

class Cart(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        primary_key=True,
        related_name='cart',
    )

    class Meta:
        db_table = 'cart'

class CartItemManager(models.Manager):
    def save_item(self, product, quantity, cart):
        return self.create(
            quantity=quantity,
            product=product,
            cart=cart,
        )

class CartItem(models.Model):
    quantity = models.PositiveIntegerField()
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='cart_items',
    )
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name='cart_items',
    )

    objects : CartItemManager = CartItemManager()
    class Meta:
        db_table='cart_item'
        unique_together = [[ 'product', 'cart']]
