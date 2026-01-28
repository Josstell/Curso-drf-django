from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.ProductListAPIView.as_view(), name='product-list'),
    path('products/info/', views.product_info, name='product-info'),
    path('products/<int:pk>/', views.ProductDetailAPIView.as_view(), name='product-detail'),
    path('orders/', views.OrderListAPIView.as_view(), name='order-list'),
    path('orders/user/', views.UserOrderListAPIView.as_view(), name='user-order-list'),
]
