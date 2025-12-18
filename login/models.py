from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    ID_usuario = models.AutoField(primary_key=True, editable=False)    
    rut = models.CharField(max_length=12, unique=True, verbose_name="RUT")
    telefono = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField(unique=True, verbose_name="Correo Electrónico")

    @property
    def es_trabajador(self):
        return self.is_staff
    
    class Meta:
        indexes = [
            models.Index(fields=['rut']),
        ]

    def __str__(self):
        return f"{self.username} ({'Trabajador' if self.is_staff else 'Cliente'})"