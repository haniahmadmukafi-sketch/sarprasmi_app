from django.urls import path
from . import views

urlpatterns = [
    path('', views.barang_list, name='barang_list'),
    path('<int:pk>/', views.barang_detail, name='barang_detail'),
]
