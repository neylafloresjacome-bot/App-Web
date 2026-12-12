from django.forms import modelform_factory
from django.shortcuts import render, redirect
from personas.models import Persona, Domicilio


# Create your views here.
def detallePersonas(request,id):
    personas = Persona.objects.get(pk=id)
    context = {'personas':personas}
    return render(request,'personas/detalle.html',context)

PersonaForm =modelform_factory(Persona,exclude=[])

def nuevaPersona(request):
    if request.method == 'POST': #fase2
        formaPersona = PersonaForm(request.POST)
        if formaPersona.is_valid():
            formaPersona.save()
            return redirect('inicio')
        else:
            return render(request,'personas/nuevo.html',{'formaPersona':formaPersona})

    else: #fase1 id request.method == 'GET'
        formaPersona = PersonaForm()
        return render(request,'personas/nuevo.html',{'formaPersona':formaPersona})

def editarPersona(request,id):
    if request.method == 'POST':
        persona = Persona.objects.get(pk=id)
        formaPersona = PersonaForm(request.POST,instance=persona)
        if formaPersona.is_valid():
            formaPersona.save()
            return redirect('inicio')
        else:
            return render(request,'personas/editar.html',{'formaPersona':formaPersona})

    else:
        persona = Persona.objects.get(pk=id)
        formaPersona = PersonaForm(instance=persona)
        return render(request,'personas/editar.html',{'formaPersona':formaPersona})

def eliminarPersona(request,id):
    persona = Persona.objects.get(pk=id)
    persona.delete()
    return redirect('inicio')
#------------------------------------------EJERCICIO--PRACTICO---DOMICILIO-------------------------------------------

def detalleDomicilios(request,id):
    domicilios = Domicilio.objects.get(pk=id)
    context = {'domicilios':domicilios}
    return render(request,'domicilios/detalleDom.html',context)

DomicilioForm =modelform_factory(Domicilio,exclude=[])

def nuevaDomicilios(request):
    if request.method == 'POST': #fase2
        formaDomicilio = DomicilioForm(request.POST)
        if formaDomicilio.is_valid():
            formaDomicilio.save()
            return redirect('inicioD')
        else:
            return render(request,'domicilios/nuevoDom.html',{'formaDomicilio':formaDomicilio})

    else:
        formaDomicilio = DomicilioForm()
        return render(request,'domicilios/nuevoDom.html',{'formaDomicilio':formaDomicilio})

def editarDomicilios(request,id):
    if request.method == 'POST':
        domicilio = Domicilio.objects.get(pk=id)
        formaDomicilio = DomicilioForm(request.POST,instance=domicilio)
        if formaDomicilio.is_valid():
            formaDomicilio.save()
            return redirect('inicioD')
        else:
            return render(request,'domicilios/editarDom.html',{'formaDomicilio':formaDomicilio})

    else:
        domicilio = Domicilio.objects.get(pk=id)
        formaDomicilio = DomicilioForm(instance=domicilio)
        return render(request,'domicilios/editarDom.html',{'formaDomicilio':formaDomicilio})

def eliminarDomicilios(request,id):
    domicilio = Domicilio.objects.get(pk=id)
    domicilio.delete()
    return redirect('inicioD')