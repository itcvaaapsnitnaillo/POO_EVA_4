from django.contrib import admin
from .models import Reserva

@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('id', 'rut_pasajero', 'FK_ID_asiento', 'fecha_reserva', 'estado')
    list_filter = ('estado', 'fecha_reserva')
    search_fields = ('rut_pasajero', 'nombre_pasajero')