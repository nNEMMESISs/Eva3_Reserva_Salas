from django.shortcuts import render , redirect , get_object_or_404
from django.utils import timezone
from django.contrib import messages
from .models import Sala, Reserva
from .forms import ReservaForm

def listado_salas(request):
    salas = Sala.objects.all()
    salas_info = []
    ahora = timezone.now()

    for sala in salas:
        #LIBERACION AUTOMATICA DE SALAS#
        ultima_reserva = Reserva.objects.filter(sala=sala).order_by('-fecha_inicio').first()
        estado = "Disponible"
        hora_fin = None

        if ultima_reserva:
            if ultima_reserva.fecha_termino > ahora:
                estado = "Reservado"
                hora_fin = ultima_reserva.fecha_termino
            #si la reserva ya termino, liberar la sala#
        salas_info.append({
            'sala': sala,
            'estado': estado,
            'hora_fin': hora_fin,
        })
    return render(request, 'reservas/home.html', {'salas_info': salas_info})

def reservar_sala(request, sala_id):
    sala = get_object_or_404(Sala, pk=sala_id)

    ultima_reserva = Reserva.objects.filter(sala=sala).order_by('-fecha_inicio').first()
    if ultima_reserva and ultima_reserva.fecha_termino > timezone.now():
        messages.error(request, 'La sala ya está reservada en este momento.')
        return redirect('home')

    if request.method == 'POST':
        form = ReservaForm(request.POST)
        if form.is_valid():
            reserva = form.save(commit=False)
            reserva.sala = sala #ASIGNAR SALA SELECCIONADA#
            reserva.save()
            messages.success(request, 'Reserva realizada con éxito.')
            return redirect('home')
    else:
        form = ReservaForm()

    return render(request, 'reservas/reservar.html', {'sala': sala, 'form':form})                