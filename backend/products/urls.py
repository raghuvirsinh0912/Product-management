from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<int:id>/', views.product_detail),
    path('add/', views.add_product),
    path('edit/<int:id>/', views.edit_product),
    path('delete/<int:id>/', views.delete_product),
]
