# studio/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.client_list, name='client_list'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('clients/add/', views.client_create, name='client_create'),
    path('clients/<int:id>/', views.client_detail, name='client_detail'),
    path('orders/', views.orders_placeholder, name='orders'),
    path('clients/<int:client_id>/measurements/', views.add_measurement, name='add_measurement'),

    path('orders/', views.order_list, name='order_list'),
    path('orders/add/', views.create_order, name='create_order'),
    path('orders/<int:id>/', views.order_detail, name='order_detail'),
    path('orders/<int:id>/update-status/', views.update_order_status, name='update_order_status'),
]