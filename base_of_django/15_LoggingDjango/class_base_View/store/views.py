from django.shortcuts import render
from django.views.generic.base import (
    View, TemplateView,RedirectView
)
from django.views.generic.detail import DetailView
from datetime import datetime
from django.views.generic.list import ListView
from django.views.generic.edit import (
    CreateView, UpdateView,DeleteView,FormView
)
from django.urls import reverse_lazy
from . import forms
from .models import Books
from django.contrib.messages.views import SuccessMessageMixin
import logging
from django.http import HttpResponse, Http404

application_logger = logging.getLogger('application-logger')
error_logger = logging.getLogger('error-logger')



class IndexView(View):
    # http_method_names = ['GET']

    def get(self, request, *args, **kwargs):
        book_form = forms.BookForm()
        return render(request, 'index.html', context={
            'book_form':book_form,
        })

    def post(self, request, *args, **kwargs):
        book_form = forms.BookForm(request.POST or None)
        if book_form.is_valid():
            book_form.save()
        return render(request, 'index.html', context={
            'book_form':book_form,
        })

class HomeView(TemplateView):
    template_name = 'home.html'
    extra_context = {
        'message': 'ホームです'
    }

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        application_logger.debug('ホーム画面が表示されます')
        if kwargs.get('name')=='ああああ':
            error_logger.error('この名前は利用できません')
            raise Http404('検索できません')
        context['name'] = kwargs.get('name')
        context['time'] = datetime.now()
        return context

class BookDetailView(DetailView):
    model = Books
    template_name = 'book.html'
    context_object_name = 'book'
    pk_url_kwarg = 'book_pk'
    slug_field = 'name'
    # queryset = Books.objects.filter(price__gt=1000)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        book = context.get('book')
        print(book)
        if book:
            context.update({
                'price_with_tax': book.price *1.1
            })
        return context

class BookListView(ListView):
    model = Books
    template_name = 'book_list.html'
    ordering = ['price', 'name']
    context_object_name = 'books'
    # queryset = Books.objects.filter(price__gt=1000) # 静的
    paginate_by = 3

    #動的
    def get_queryset(self):
        qs = super().get_queryset()
        price_gt = self.request.GET.get('price_gt')
        if price_gt:
            qs = qs.filter(price__gte=price_gt)
        return qs

class BookCreateView(CreateView):
    # model = Books
    # fields = ['name', 'description', 'price',]
    form_class = forms.BookForm
    template_name = 'add_book.html'
    success_url = reverse_lazy('store:list_books')
    # initial = {
    #     'name':'Name1',
    # }

    def form_valid(self, form):
        # form.instance.name = form.instance.name.lower()
        return super().form_valid(form)

class BookUpadateView(SuccessMessageMixin, UpdateView):
    template_name = 'update_book.html'
    model = Books
    # fields = ['name']
    form_class = forms.BookForm
    success_message = '%(name)sに更新成功しました。値段は%(price)s円です。'

    def get_success_url(self):
        return reverse_lazy('store:detail_book', kwargs={'book_pk':self.object.pk})

class BookDeleteView(DeleteView):
    model = Books
    template_name = 'delete_book.html'
    success_url = reverse_lazy('store:list_books')

class BookFormView(FormView):
    template_name = 'form_book.html'
    form_class = forms.BookForm
    success_url = reverse_lazy('store:list_books')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)

class BookRedirectView(RedirectView):
    url = reverse_lazy('store:list_books')

    def get_redirect_url(self, *args, **kwargs):
        if 'pk' in kwargs:
            book = Books.objects.get(pk=kwargs['pk']).first()
            if book:
                return reverse_lazy('store:edit_book', kwargs=kwargs)
        return reverse_lazy('store:list_books')