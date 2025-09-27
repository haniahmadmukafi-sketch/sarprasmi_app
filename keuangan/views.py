from django.shortcuts import render
from .models import Pemasukan, Pengeluaran

def pemasukan_list(request):
    data = Pemasukan.objects.all()
    return render(request, 'keuangan/pemasukan_list.html', {'data': data})

def pengeluaran_list(request):
    data = Pengeluaran.objects.all()
    return render(request, 'keuangan/pengeluaran_list.html', {'data': data})
