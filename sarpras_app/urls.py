from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('inventaris/', include('inventaris.urls')),
    path('keuangan/', include('keuangan.urls')),
    path('agenda/', include('agenda.urls')),
    path('alisa/', include('alisa.urls')),
]
