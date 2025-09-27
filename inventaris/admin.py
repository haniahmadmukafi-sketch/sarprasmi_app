from django.contrib import admin
from .models import Kategori, Barang

@admin.register(Kategori)
class KategoriAdmin(admin.ModelAdmin):
    list_display = ('id','nama')

@admin.register(Barang)
class BarangAdmin(admin.ModelAdmin):
    list_display = ('id','nama','kode','kategori','jumlah','kondisi','lokasi','tanggal_input')
    search_fields = ('nama','kode')
    list_filter = ('kondisi','kategori')
