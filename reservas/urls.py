from django.urls import path
from . import views
urlpatterns = [
    path('', views.listado_salas, name='home'),
    path('reservar/<int:sala_id>/', views.reservar_sala, name='reservar_sala'),
]