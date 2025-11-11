# orders/urls.py
from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('', views.create_topup, name='create_topup'),
    path('orders/', views.list_topups, name='list_topups'),
]
