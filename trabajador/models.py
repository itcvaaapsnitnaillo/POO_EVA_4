from django.db import models
import uuid

class Vuelo(models.Model):
    ESTADOS_VUELO = [
        ('disponible', 'Disponible'),
        ('lleno', 'Lleno'),
        ('finalizado', 'Finalizado'),
    ]

    N_vuelo = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)    
    origen = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    fecha_salida = models.DateTimeField()
    fecha_fin = models.DateTimeField()

    precio_base = models.DecimalField(max_digits=10, decimal_places=2)
    estado = models.CharField(max_length=15, choices=ESTADOS_VUELO, default='disponible')

    class Meta:
        indexes = [
            models.Index(fields=['estado']),
            models.Index(fields=['fecha_salida']),
        ]

    def __str__(self):
        return f"{self.N_vuelo} ({self.origen} -> {self.destino})"
    

    def generar_asientos_base(self, filas=10):
        letras = ['A', 'B', 'C', 'D', 'E', 'F']
        asientos_a_crear = []
        
        for fila in range(1, filas + 1):
            for col_idx, letra in enumerate(letras):
                if letra in ['A', 'F']: tipo = 'VEN'
                elif letra in ['C', 'D']: tipo = 'PAS'
                else: tipo = 'CEN'
                
                asientos_a_crear.append(Asiento(
                    vuelo=self,
                    numero=f"{fila}{letra}",
                    fila_y=fila,
                    columna_x=col_idx,
                    tipo=tipo,
                    estado='disponible'
                ))
        Asiento.objects.bulk_create(asientos_a_crear)

class Asiento(models.Model):
    TIPOS = [('VEN', 'Ventana'), ('PAS', 'Pasillo'), ('CEN', 'Centro')]
    ESTADOS_ASIENTO = [
        ('disponible', 'Disponible'), 
        ('reservado', 'Reservado'),  
        ('comprado', 'Comprado'),   
    ]
    
    vuelo = models.ForeignKey(Vuelo, on_delete=models.CASCADE, related_name='asientos') #related_name con este los podemos buscar al berre para no tener que recorrer todos los asientos buscando los del vuelo 
    numero = models.CharField(max_length=5)
    fila_y = models.IntegerField()
    columna_x = models.IntegerField()
    tipo = models.CharField(max_length=3, choices=TIPOS)
    estado = models.CharField(
        max_length=15, 
        choices=ESTADOS_ASIENTO, 
        default='disponible'
    )    

    class Meta:
        unique_together = ('vuelo', 'fila_y', 'columna_x')
        indexes = [
            models.Index(fields=['estado', 'vuelo', 'fila_y', 'columna_x']),
        ]

    def __str__(self):
        return f"{self.numero} - {self.vuelo.N_vuelo}"

class Paquete(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    precio_paquete = models.DecimalField(max_digits=12, decimal_places=2)
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

class PaqueteDeVuelos(models.Model):
    paquete = models.ForeignKey(Paquete, on_delete=models.CASCADE)
    vuelo = models.ForeignKey(Vuelo, on_delete=models.CASCADE)

    class Meta:
        verbose_name_plural = "Paquetes de Vuelos"
        unique_together = ('paquete', 'vuelo')