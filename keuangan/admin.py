from django.contrib import admin
from .models import Pemasukan, Pengeluaran

@admin.register(Pemasukan)
class PemasukanAdmin(admin.ModelAdmin):
    list_display = ('id','sumber','jumlah','tanggal')
    search_fields = ('sumber',)

@admin.register(Pengeluaran)
class PengeluaranAdmin(admin.ModelAdmin):
    list_display = ('id','tujuan','jumlah','tanggal')
    search_fields = ('tujuan',)
