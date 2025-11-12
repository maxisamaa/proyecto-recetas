from django.db import models

# Create your models here.

class Receta(models.Model):
    nombre=models.CharField(max_length=200)
    descripcion=models.TextField()
    ingredientes=models.TextField()
    instrucciones=models.TextField()

    def __str__(self):
        return self.nombre
class EventoCulinario(models.Model):
    nombre = models.CharField(max_length=100)
    fecha = models.DateField()
    ubicacion = models.CharField(max_length=150, blank=True, null=True)
    def __str__(self):
        return self.nombre