from django.contrib import admin
from .models import AgendaKerja

@admin.register(AgendaKerja)
class AgendaAdmin(admin.ModelAdmin):
    list_display = ('id','judul','tanggal','status')
    list_filter = ('status',)
