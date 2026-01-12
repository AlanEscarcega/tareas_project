from django.shortcuts import render
from .models import Tarea

#Create your views here.

def inicio(request):
    tareas = Tarea.objects.all()
    return render(request, 'inicio.html', {'tareas': tareas})
