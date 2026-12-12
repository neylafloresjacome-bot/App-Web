"""
URL configuration for sap project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from personas.views import detallePersonas, nuevaPersona, editarPersona, eliminarPersona, nuevaDomicilios, \
    eliminarDomicilios, editarDomicilios, detalleDomicilios
from webapp.views import Bienvenido, BienvenidoDomicilios

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', Bienvenido, name='inicio'),
    path('detalle/<int:id>/', detallePersonas, name='Detalle'),
    path('Nuevo/', nuevaPersona, name='nuevaPersona'),
    path('editar/<int:id>/', editarPersona, name='editar'),
    path('eliminar/<int:id>/', eliminarPersona, name='eliminar'),
    path('domicilios/', BienvenidoDomicilios, name='inicioD'),
    path('detalleDom/<int:id>/', detalleDomicilios, name='detalleD'),
    path('NuevoDom/', nuevaDomicilios, name='nuevaDomicilio'),
    path('editarDom/<int:id>/', editarDomicilios, name='editarD'),
    path('eliminarDom/<int:id>/', eliminarDomicilios, name='eliminarD'),
]
