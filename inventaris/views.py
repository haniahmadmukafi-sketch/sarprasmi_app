from django.shortcuts import render, get_object_or_404
from .models import Barang

def barang_list(request):
    barang = Barang.objects.all()
    return render(request, 'inventaris/barang_list.html', {'barang': barang})

def barang_detail(request, pk):
    item = get_object_or_404(Barang, pk=pk)
    return render(request, 'inventaris/barang_detail.html', {'item': item})
