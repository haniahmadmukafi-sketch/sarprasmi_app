from django.urls import path
from . import views

urlpatterns = [
    path('pemasukan/', views.pemasukan_list, name='pemasukan_list'),
    path('pengeluaran/', views.pengeluaran_list, name='pengeluaran_list'),
]
