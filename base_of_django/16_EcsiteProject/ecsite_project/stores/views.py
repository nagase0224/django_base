import json

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from django.views.generic import DetailView, ListView, View

from .models import Cart, CartItem, Product


class ProductListView(LoginRequiredMixin, ListView):
    model = Product
    template_name = 'stores/product_list.html'
    #product_listにproduct一覧が保存されている
    context_object_name = 'products'
    paginate_by = 10

    def get_queryset(self):
        query = super().get_queryset()
        product_type_name = self.request.GET.get('product_type_name')
        product_name = self.request.GET.get('product_name')
        if product_type_name:
            query = query.filter(
                product_type__name=product_type_name,
            )
        if product_name:
            query = query.filter(
                name=product_name,
            )
        order_by_price = self.request.GET.get('order_by_price', '0')
        if order_by_price =='1':
            query = query.order_by('price')
        elif order_by_price == '2':
            query = query.order_by('-price')
        return query

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['product_type_name'] = self.request.GET.get('product_type_name', '')
        order_by_price = self.request.GET.get('order_by_price', '0')
        context['order_by_price'] = order_by_price
        context['ascending'] = order_by_price =='1'
        context['descending'] = order_by_price =='2'
        return context


class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'stores/product_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cart_item = CartItem.objects.filter(
            cart__user=self.request.user,
            product=self.object,
        ).first()
        context["is_added"] = bool(cart_item)
        context['cart_quantity'] = cart_item.quantity if cart_item else None
        return context

@method_decorator(csrf_protect, name='dispatch')
class AddProductView(LoginRequiredMixin, View):
    http_method_names = ['post']

    def post(self, request, *args, **kwargs):
        if not self.request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse(
                {'message':'リクエストが不正です'},
                status=400,
            )
        print(request.body)
        data = json.loads(request.body)
        product_id = data.get('product_id')
        quantity = data.get('quantity')
        try:
            quantity = int(quantity)
        except ValueError:
            return JsonResponse(
                {'message': 'リクエストが不正です'},
                status = 400,
            )
        product = get_object_or_404(Product, id=product_id)
        if quantity > product.stock:
            return JsonResponse(
                {'message':'在庫数を超えています'},
                status=400,
            )
        if quantity <= 0:
            return JsonResponse(
                {'message': '0より大きい値を入力してください'},
                status = 400,
            )
        cart, _ = Cart.objects.get_or_create(user=request.user)
        CartItem.objects.save_item(
            quantity=quantity,
            product=product,
            cart=cart,
        )
        return JsonResponse({
            'message':'商品を追加しました',
        })

method_decorator(csrf_protect, name='dispatch')
class CartItemView(LoginRequiredMixin, View):
    http_method_names = ['post', 'put', 'delete']

    def validate_request(self,request):
        if not request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse(
                {'message':'リクエストが不正です'},
                status=400,
            )

    def validate_quantity(self, quantity, product):
        try:
            quantity = int(quantity)
        except ValueError:
            return JsonResponse(
                {'message': 'リクエストが不正です'},
                status = 400,
            )
        if quantity > product.stock:
            return JsonResponse(
                {'message':'在庫数を超えています'},
                status=400,
            )
        if quantity <= 0:
            return JsonResponse(
                {'message': '0より大きい値を入力してください'},
                status = 400,
            )
        return quantity


    def post(self, request, *args, **kwargs):
        error_message = self.validate_request(request)
        if error_message:
            return error_message
        print(request.body)
        data = json.loads(request.body)
        product_id = data.get('product_id')
        quantity = data.get('quantity')
        product = get_object_or_404(Product, id=product_id)
        validated_quantity = self.validate_quantity(quantity, product)
        if isinstance(validated_quantity, JsonResponse):
            return quantity
        cart, _ = Cart.objects.get_or_create(user=request.user)
        CartItem.objects.save_item(
            quantity=validated_quantity,
            product=product,
            cart=cart,
        )
        return JsonResponse({
            'message':'商品を追加しました',
        })

    def put(self, request, *args, **kwargs):
        error_message = self.validate_request(request)
        if error_message:
            return error_message
        print(request.body)
        data = json.loads(request.body)
        product_id = data.get('product_id')
        quantity = data.get('quantity')
        product = get_object_or_404(Product, id=product_id)
        validated_quantity = self.validate_quantity(quantity, product)
        if isinstance(validated_quantity, JsonResponse):
            return quantity
        cart= Cart.objects.get(user=request.user)
        cart_item = get_object_or_404(CartItem, cart=cart, product=product)
        cart_item.quantity = validated_quantity
        cart_item.save()
        return JsonResponse({
            'message':'商品を更新しました',
        })

    def delete(self, request, *args, **kwargs):
        error_message = self.validate_request(request)
        if error_message:
            return error_message
        print(request.body)
        data = json.loads(request.body)
        product_id = data.get('product_id')

        product = get_object_or_404(Product, id=product_id)


        cart= Cart.objects.get(user=request.user)
        cart_item = get_object_or_404(CartItem, cart=cart, product=product)
        cart_item.delete()
        return JsonResponse({
            'message':'商品を更新しました',
        })

