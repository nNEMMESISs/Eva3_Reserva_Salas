from django.db import models
from django.utils import timezone
import datetime

class Sala(models.Model):
    nombre = models.CharField(max_length=50)
    capacidad = models.IntegerField()
    disponible = models.BooleanField(default=True, verbose_name="¿Sala Disponible?")

    def __str__(self):
        return self.nombre
    
class Reserva(models.Model):
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    rut_estudiante = models.CharField(max_length=12)
    fecha_inicio = models.DateTimeField(auto_now_add=True) #SE PONE LA HORA ACTUAL SOLA#
    fecha_termino = models.DateTimeField(null=True, blank=True) #SE CALCULA SOLA#

    def save(self, *args, **kwargs):
        #SI NO HAY FECHA DE TERMINO SE SUMAN 2 HORAS A LA HORA ACUAL#
        if not self.fecha_termino:
            self.fecha_termino = timezone.now() + datetime.timedelta(hours=2)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Reserva de {self.sala.nombre} al rut {self.rut_estudiante}"    