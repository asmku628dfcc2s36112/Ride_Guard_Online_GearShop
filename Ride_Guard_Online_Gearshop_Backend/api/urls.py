from django.urls import path

from . import views

urlpatterns = [
    path('', views.api_root),
    path('products/', views.product_list),
    path('products/<str:product_id>/', views.product_detail),
    path('auth/signup/', views.signup),
    path('auth/login/', views.login),
    path('cart/<str:user_email>/', views.cart_detail),
    path('cart/add/', views.cart_add),
    path('cart/update/', views.cart_update),
    path('cart/remove/', views.cart_remove),
]
