from django.db import models

class AgendaKerja(models.Model):
    judul = models.CharField(max_length=200)
    deskripsi = models.TextField()
    tanggal = models.DateField()
    status = models.CharField(max_length=50, choices=[('belum','Belum Dikerjakan'),('selesai','Selesai')], default='belum')
    def _str_(self):
        return f"{self.judul} ({self.tanggal})"
