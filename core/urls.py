from django.urls import path
from core.views import homepage, buy_product, order_placed


urlpatterns = [
    path('',homepage, name='homepage'),
    path('buy/<int:product_id>/', buy_product, name='buy_product'),
    path('order_placed/<int:t_id>/', order_placed, name='order_placed'),
]
