from django.db import models

# Create your models here.
class Domicilio(models.Model):
    calle = models.CharField(max_length=200)
    no_calle = models.IntegerField()
    pais = models.CharField(max_length=200)

    def __str__(self):
        return f'{self.calle} {self.no_calle} {self.pais}'

class Persona(models.Model):
    nombre = models.CharField(max_length=200)
    apellido = models.CharField(max_length=200)
    edad = models.IntegerField()
    email = models.EmailField(max_length=200)
    domicilio = models.ForeignKey(Domicilio,on_delete=models.SET_NULL,null=True)

    def __str__(self):
        return f'{self.nombre} {self.apellido}'
