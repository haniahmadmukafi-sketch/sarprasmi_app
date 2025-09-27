from django.db import models

class Kategori(models.Model):
    nama = models.CharField(max_length=100)
    def _str_(self):
        return self.nama

class Barang(models.Model):
    nama = models.CharField(max_length=200)
    kode = models.CharField(max_length=50, unique=True)
    kategori = models.ForeignKey(Kategori, on_delete=models.SET_NULL, null=True, blank=True)
    jumlah = models.PositiveIntegerField(default=0)
    kondisi = models.CharField(max_length=50, choices=[('baik','Baik'),('rusak','Rusak'),('hilang','Hilang')], default='baik')
    lokasi = models.CharField(max_length=200, blank=True, null=True)
    tanggal_input = models.DateField(auto_now_add=True)
    def _str_(self):
        return f"{self.nama} ({self.kode})"
