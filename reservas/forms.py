from django import forms
from .models import Reserva

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['rut_estudiante'] #USUARIO SOLO INGRESA EL RUT#
        widgets = {
            'rut_estudiante': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 12345678-9'}),
        }