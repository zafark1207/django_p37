from functools import total_ordering
from unicodedata import category

from django.contrib.auth import logout, authenticate, login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import F, Q
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView, DetailView

from apps.models import Product, Cart, Category, Todo


class CategoryMixin:
    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(object_list=object_list, **kwargs)
        context['categories'] = Category.objects.all()
        return context


class ProductListView(CategoryMixin, ListView):
    queryset = Product.objects.all()
    template_name = 'apps/product-grid.html'
    context_object_name = 'products'
    paginate_by = 1

    def get_queryset(self):
        qs = super().get_queryset()
        if _category := self.request.GET.get('category'):
            qs = qs.filter(category_id=_category)

        if search := self.request.GET.get('search'):
            qs = qs.filter(Q(name__icontains=search) | Q(description__icontains=search))

        return qs


# def product_list_page(request):
#     context = {
#         'products': Product.objects.all()
#     }
#
#     return render(request, 'apps/product-grid.html', context)


class ProductDetailView(CategoryMixin, DetailView):
    queryset = Product.objects.all()
    template_name = 'apps/product-details.html'


def product_detail_page(request, pk):
    product = get_object_or_404(Product, id=pk)

    context = {
        'product': product
    }

    return render(request, 'apps/product-details.html', context)


class CustomLoginView(LoginView):
    template_name = 'apps/auth/login.html'
    next_page = reverse_lazy('product_list_page')


# def login_page(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')
#         user = authenticate(request, username=username, password=password)
#         if user:
#             login(request, user)
#             return redirect('product_list_page')
#
#     return render(request, 'apps/auth/login.html')


def register_page(request):
    return render(request, 'apps/register.html')


class CustomLogoutView(View):
    def get(self, request, *args, **kwargs):
        logout(request)
        return redirect('product_list_page')


# def logout_page(request):
#     logout(request)
#     return redirect('product_list_page')


class ShoppingCartListView(CategoryMixin, LoginRequiredMixin, ListView):
    queryset = Cart.objects.all()
    template_name = 'apps/shopping-cart.html'
    context_object_name = 'carts'

    def get_queryset(self):
        qs = super().get_queryset()
        return qs.filter(user=self.request.user)

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(object_list=object_list, **kwargs)
        user = self.request.user

        total_price = 0
        total_count = 0
        for cart in user.carts.all():
            total_price += cart.product.current_price * cart.quantity
            total_count += cart.quantity
        context['total_price'] = total_price
        context['total_count'] = total_count

        return context


class AddShoppingCart(LoginRequiredMixin, View):
    # def get(self, request, pk, *args, **kwargs):
    #     product = Product.objects.get(pk=pk)
    #     Cart.objects.create(user=request.user, product=product)
    #     return redirect('shopping_cart_page')

    def get(self, request, pk, *args, **kwargs):
        product = get_object_or_404(Product, pk=pk)
        cart, created = Cart.objects.get_or_create(user=request.user, product=product)
        if not created:
            cart.quantity = F('quantity') + 1
            cart.save()
        return redirect(request.META.get('HTTP_REFERER'))


class RemoveShoppingCart(LoginRequiredMixin, View):
    # def get(self, request, pk, *args, **kwargs):
    #     if request.user.is_authenticated:
    #         product = Product.objects.get(pk=pk)
    #         Cart.objects.filter(user=request.user, product=product).first().delete()
    #         return redirect('shopping_cart_page')
    #     return redirect('login_page')

    def get(self, request, pk, *args, **kwargs):
        Cart.objects.filter(id=pk).delete()
        return redirect('shopping_cart_page')


# def shopping_cart_page(request):
#     return render(request, 'apps/shopping-cart.html')


def checkout_page(request):
    return render(request, 'apps/checkout.html')


class TodoListView(ListView):
    queryset = Todo.objects.all()
    template_name = 'apps/todo.html'
    context_object_name = 'todos'
    paginate_by = 2

    def get_queryset(self):
        qs = super().get_queryset()
        if search := self.request.GET.get('search'):
            qs = qs.filter(Q(title__icontains=search))

        return qs


class TodoDetailView(DetailView):
    queryset = Todo.objects.all()
    template_name = 'apps/todo_detail.html'


class RemoveTodo(View):

    def get(self, request, pk, *args, **kwargs):
        Todo.objects.filter(id=pk).delete()
        return redirect('todo_list_page')
