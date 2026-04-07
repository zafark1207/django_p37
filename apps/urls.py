from django.contrib.auth.views import LogoutView
from django.urls import path

from apps.views import product_detail_page, register_page, checkout_page, ProductListView, \
    ProductDetailView, CustomLoginView, CustomLogoutView, AddShoppingCart, ShoppingCartListView, RemoveShoppingCart, \
    TodoListView, TodoDetailView, RemoveTodo

urlpatterns = [
    path('', ProductListView.as_view(), name='product_list_page'),
    path('product-detail/<int:pk>', ProductDetailView.as_view(), name='product_detail_page'),
    path('login', CustomLoginView.as_view(), name='login_page'),
    path('register', register_page, name='register_page'),
    path('cart', ShoppingCartListView.as_view(), name='shopping_cart_page'),
    path('checkout', checkout_page, name='checkout_page'),
    path('logout', CustomLogoutView.as_view(), name='logout_page'),
    path('cart/<int:pk>', AddShoppingCart.as_view(), name='add_to_cart'),
    path('remove-cart/<int:pk>/', RemoveShoppingCart.as_view(), name='remove_from_cart'),
    path('todo', TodoListView.as_view(), name='todo_list_page'),
    path('todo-detail/<int:pk>', TodoDetailView.as_view(), name='todo_detail_page'),
    path('remove-todo/<int:pk>', RemoveTodo.as_view(), name='remove_todo'),


]
