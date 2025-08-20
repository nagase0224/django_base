from django.urls import path

from .views import CartItemView, ProductDetailView, ProductListView

app_name = 'stores'

urlpatterns = [
    path('product_list/', ProductListView.as_view(), name='product_list'),
    path('product_detail/<int:pk>', ProductDetailView.as_view(), name='product_detail'),
    path('cart_item/', CartItemView.as_view(), name='cart_item'),
]
