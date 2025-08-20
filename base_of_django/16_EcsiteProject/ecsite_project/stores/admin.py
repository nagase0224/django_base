from django.contrib import admin

# Register your models here.
from .models import Manufacturer, Product, ProductPicture, ProductType

admin.site.register(
    [ProductType, Manufacturer, Product, ProductPicture],
)
