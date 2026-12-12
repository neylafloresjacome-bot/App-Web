from django.http import HttpResponse
from django.shortcuts import render

from personas.models import Persona, Domicilio


# Create your views here.
def Bienvenido(request):
    no_personas = Persona.objects.count()
    personas = Persona.objects.all()
    context = {'no_personas': no_personas,
               'todas_personas': personas}
    return render (request,'bienvenido.html',context)

def BienvenidoDomicilios(request):
     no_domicilios = Domicilio.objects.count()
     domicilios = Domicilio.objects.all()
     context = {'no_domicilios': no_domicilios,
                'todos_domicilios': domicilios}
     return render (request,'BienvenidoDomicilios.html',context)
