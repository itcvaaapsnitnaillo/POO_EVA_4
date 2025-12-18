from django.shortcuts import render, get_object_or_404, redirect
from .models import Vuelo
from django.db.models import Sum, Q
from web_clientes.models import Reserva
from django.utils import timezone


def lista_vuelos(request):
    # Base: Traer todos los vuelos disponibles ordenados por fecha
    vuelos = Vuelo.objects.filter(estado='disponible').order_by('fecha_salida')
    
    # 1. Capturar parámetros de búsqueda (Origen, Destino y Fecha)
    query_origen = request.GET.get('origen')
    query_destino = request.GET.get('destino')
    fecha_filtro = request.GET.get('fecha')

    # 2. Filtro por Origen (si el usuario escribió algo)
    if query_origen:
        vuelos = vuelos.filter(origen__icontains=query_origen)

    # 3. Filtro por Destino (si el usuario escribió algo)
    if query_destino:
        vuelos = vuelos.filter(destino__icontains=query_destino)

    # 4. Filtro por Fecha (Día específico)
    if fecha_filtro:
        vuelos = vuelos.filter(fecha_salida__date=fecha_filtro)
    
    return render(request, 'trabajador/lista_vuelos.html', {
        'vuelos': vuelos,
        'origen_actual': query_origen or '',
        'destino_actual': query_destino or '',
        'fecha_actual': fecha_filtro or ''
    })

def detalle_vuelo(request, vuelo_id):
    vuelo = get_object_or_404(Vuelo, pk=vuelo_id)
    asientos = vuelo.asientos.all().order_by('fila_y', 'columna_x')
    
    return render(request, 'trabajador/detalle_vuelo.html', {
        'vuelo': vuelo,
        'asientos': asientos
    })



def reporte_ventas(request):
    if not request.user.is_staff:
        return redirect('trabajador:lista_vuelos')

    reservas = Reserva.objects.filter(estado='pagado')

    destino_query = request.GET.get('destino')
    if destino_query: #si trae destino
        palabras = destino_query.split()
        filtros_combinados = Q()
        for palabra in palabras:
            filtros_combinados &= Q(FK_ID_asiento__vuelo__destino__icontains=palabra)
        reservas = reservas.filter(filtros_combinados)

    fecha_inicio = request.GET.get('fecha_inicio')
    if fecha_inicio:# si trae fecha
        reservas = reservas.filter(fecha_reserva__date=fecha_inicio)
    else:# si no trae na
        reservas = reservas.filter(fecha_reserva__date=timezone.now().date())

    total_recaudado = reservas.aggregate(Sum('monto_total'))['monto_total__sum'] or 0
    
    return render(request, 'trabajador/reporte_ventas.html', {
        'reservas': reservas,
        'total': total_recaudado,
        'fecha_actual': fecha_inicio or str(timezone.now().date()),
        'destino_actual': destino_query or ''
    })