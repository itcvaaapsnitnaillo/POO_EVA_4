from django.db import models
from django.conf import settings 
from trabajador.models import Vuelo, Asiento, Paquete

class Reserva(models.Model):
    ESTADOS = [
        ('reservado', 'Reservado (Pendiente de Pago)'),
        ('pagado', 'Pagado (Confirmado)'),
        ('cancelado', 'Cancelado (Reembolsado)'),
        ('reagendado', 'Reagendado (Transferido)'),
    ]

    FK_ID_usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='mis_reservas'
    )
    
    rut_pasajero = models.CharField(max_length=12)
    nombre_pasajero = models.CharField(max_length=100)
    FK_ID_asiento = models.ForeignKey(Asiento, on_delete=models.CASCADE, verbose_name="Asiento Asignado")
    FK_ID_paquete = models.ForeignKey(Paquete, on_delete=models.SET_NULL, null=True, blank=True)
    
    fecha_reserva = models.DateTimeField(auto_now_add=True)
    monto_total = models.DecimalField(max_digits=10, decimal_places=2)
    
    estado = models.CharField(max_length=20, choices=ESTADOS, default='reservado')

    nueva_reserva = models.OneToOneField(
        'self', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='reserva_anterior'
    )
    class Meta:
        verbose_name = "Reserva"
        verbose_name_plural = "Reservas"
        indexes = [
            models.Index(fields=['rut_pasajero']),
            models.Index(fields=['fecha_reserva']),
        ]

    def __str__(self):
        return f"Reserva {self.id} - {self.rut_pasajero}"