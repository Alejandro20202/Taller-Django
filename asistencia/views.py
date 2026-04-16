from django.shortcuts import render
from .forms import AsistenciaForm

def crear_asistencia(request):
    form = AsistenciaForm(request.POST or None)

    if form.is_valid():
        form.save()
        form = AsistenciaForm()

    return render(request, 'asistencia/form.html', {'form': form})