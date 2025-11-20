from django.contrib import admin
from .models import Sala, Reserva
from django.utils import timezone

@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'capacidad', 'estado_actual')
    
    def estado_actual(self, obj):
        #Muestra el estado real de la sala basado en las reservas#
        ultima_reserva = Reserva.objects.filter(sala=obj).order_by('-fecha_inicio').first()
        if ultima_reserva and ultima_reserva.fecha_termino and ultima_reserva.fecha_termino > timezone.now():
            return ' Reservada'
        return ' Disponible'
    estado_actual.short_description = 'Estado'

@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('sala', 'rut_estudiante', 'fecha_inicio', 'fecha_termino')
    readonly_fields = ('fecha_inicio',) # Solo fecha_inicio es automática