from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def vista_pagina_inicio(request):
    return HttpResponse('Pagina Inicio')

def vista_pagina_acercade(request):
    contexto = {'nombre': 'Alicia', 'edad': 26}
    return render(request, 'paginas/acercade.html', contexto)

