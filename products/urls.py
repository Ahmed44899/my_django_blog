from django.urls import path
from . import views

urlpatterns = [
    path('product',views.product,name='product'),
    path('',views.products,name='products'),
    path('create/',views.create_product,name='create_product'),
    path('product_details/<int:pk>', views.product_details, name = 'product_details'),
    path('update_product/<int:pk>', views.update_product, name = 'update_product'),
    path('delete_product/<int:pk>', views.delete_product, name = 'delete_product'),
]
