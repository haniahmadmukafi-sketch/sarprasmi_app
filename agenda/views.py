from django.shortcuts import render
from .models import AgendaKerja

def agenda_list(request):
    agenda = AgendaKerja.objects.all()
    return render(request, 'agenda/agenda_list.html', {'agenda': agenda})
