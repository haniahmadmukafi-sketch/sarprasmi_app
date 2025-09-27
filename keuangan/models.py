from django.db import models

class Pemasukan(models.Model):
    sumber = models.CharField(max_length=100)
    jumlah = models.DecimalField(max_digits=15, decimal_places=2)
    tanggal = models.DateField(auto_now_add=True)
    keterangan = models.TextField(blank=True, null=True)
    def _str_(self):
        return f"{self.sumber} - {self.jumlah}"

class Pengeluaran(models.Model):
    tujuan = models.CharField(max_length=100)
    jumlah = models.DecimalField(max_digits=15, decimal_places=2)
    tanggal = models.DateField(auto_now_add=True)
    keterangan = models.TextField(blank=True, null=True)
    def _str_(self):
        return f"{self.tujuan} - {self.jumlah}"
