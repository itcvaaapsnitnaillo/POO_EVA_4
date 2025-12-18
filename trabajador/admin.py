from django.contrib import admin
from .models import Vuelo, Asiento, Paquete, PaqueteDeVuelos

class PaqueteVueloInline(admin.TabularInline):
    model = PaqueteDeVuelos
    extra = 1

@admin.register(Vuelo)
class VueloAdmin(admin.ModelAdmin):
    list_display = ('N_vuelo', 'origen', 'destino', 'fecha_salida', 'estado')
    list_filter = ('estado', 'origen')
    actions = ['crear_asientos_automaticos']

    @admin.action(description="Generar 60 asientos base para este vuelo")
    def crear_asientos_automaticos(self, request, queryset):
        for vuelo in queryset:
            vuelo.generar_asientos_base(filas=10)
        self.message_user(request, "Asientos generados con éxito.")

@admin.register(Asiento)
class AsientoAdmin(admin.ModelAdmin):
    list_display = ('numero', 'vuelo', 'tipo', 'estado')
    list_filter = ('estado', 'tipo', 'vuelo')

@admin.register(Paquete)
class PaqueteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio_paquete', 'disponible')
    inlines = [PaqueteVueloInline]