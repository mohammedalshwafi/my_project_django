from django.urls import path
from . import views

urlpatterns = [
    # الواجهة الأمامية
    path('', views.home, name='home'),
    path('shop/', views.shop, name='shop'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'), # هذا الرابط الذي كان يسبب الخطأ
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('add-to-cart/<int:pk>/', views.add_to_cart, name='add_to_cart'),

    # الحسابات
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),

    # لوحة التحكم (الداشبورد)
    path('dashboard/', views.dashboard_index, name='dashboard'),
    path('dashboard/products/', views.dashboard_products, name='dashboard_products'),
    path('dashboard/products/add/', views.add_product, name='add_product'),
    path('dashboard/products/edit/<int:pk>/', views.edit_product, name='edit_product'),
    path('dashboard/products/delete/<int:pk>/', views.delete_product, name='delete_product'),
    path('dashboard/orders/', views.dashboard_orders, name='dashboard_orders'),
    path('dashboard/users/', views.dashboard_users, name='dashboard_users'),
    path('dashboard/users/toggle/<int:pk>/', views.toggle_user_status, name='toggle_user_status'),
    path('dashboard/products/add/', views.add_product, name='add_product'),
    path('dashboard/products/edit/<int:pk>/', views.edit_product, name='edit_product'),
    path('dashboard/products/delete/<int:pk>/', views.delete_product, name='delete_product'),
]