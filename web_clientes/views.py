from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from trabajador.models import Asiento, Paquete, PaqueteDeVuelos
from .models import Reserva
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, Q


@login_required
def confirmar_reserva(request, asiento_id):
    asiento = get_object_or_404(Asiento, pk=asiento_id)
    
    # Si el asiento ya no está disponible, lo mandamos fuera
    if asiento.estado != 'disponible':
        messages.warning(request, "Este asiento ya no está disponible.")
        return redirect('trabajador:lista_vuelos')

    if request.method == 'POST':
        # LÓGICA DE DATOS
        if request.user.is_authenticated and not request.user.is_staff:
            rut = request.user.rut
            nombre = request.user.get_full_name()
            usuario_obj = request.user
        else:
            # Esto captura los datos que el empleado escribe en el formulario
            rut = request.POST.get('rut')
            nombre = request.POST.get('nombre')
            usuario_obj = None

        # TRANSACCIÓN Y CREACIÓN
        try:
            with transaction.atomic():
                nueva_reserva = Reserva.objects.create(
                    FK_ID_usuario=usuario_obj,
                    rut_pasajero=rut,
                    nombre_pasajero=nombre,
                    FK_ID_asiento=asiento,
                    monto_total=asiento.vuelo.precio_base,
                    estado='pagado'
                )
                asiento.estado = 'comprado'
                asiento.save()
            
            # Si todo sale bien, mostramos éxito
            return render(request, 'web_clientes/exito.html', {'reserva': nueva_reserva})
        
        except Exception as e:
            messages.error(request, f"Error al procesar la reserva: {e}")
            return redirect('trabajador:lista_vuelos')

    # SI EL MÉTODO ES GET (Carga inicial del formulario)
    return render(request, 'web_clientes/formulario_reserva.html', {'asiento': asiento})

@login_required
def mis_reservar(request):
    mis_viajes = request.user.mis_reservas.all() 
    
    return render(request, 'web_clientes/mis_reservas.html', {
        'reservas': mis_viajes
    })

def detalle_boleto(request, reserva_id):
    reserva = get_object_or_404(Reserva, pk=reserva_id)
    return render(request, 'web_clientes/detalle_boleto.html', {'reserva': reserva})


def cancelar_reserva(request, reserva_id):
    reserva = get_object_or_404(Reserva, pk=reserva_id)
    
    with transaction.atomic():
        asiento = reserva.FK_ID_asiento
        asiento.estado = 'disponible'
        asiento.save()
        
        reserva.estado = 'cancelado'
        reserva.save()
        
    messages.info(request, "Reserva anulada. El asiento ha sido liberado.")
    return redirect('web_clientes:mis_reservas')

"""
def lista_paquetes(request):
    paquetes = Paquete.objects.filter(disponible=True)
    datos_paquetes = []

    for p in paquetes:
        vuelos_relacionados = PaqueteDeVuelos.objects.filter(paquete=p).select_related('vuelo') #select_related es como un join 
        datos_paquetes.append({
            'paquete': p,
            'vuelos': [rel.vuelo for rel in vuelos_relacionados]
        })

    return render(request, 'web_clientes/lista_paquetes.html', {'datos_paquetes': datos_paquetes})

"""
def lista_paquetes(request):
    query_salida = request.GET.get('salida')
    query_destino = request.GET.get('destino')
    
    paquetes = Paquete.objects.filter(disponible=True)

    if query_salida:
        paquetes = paquetes.filter(paquetedevuelos__vuelo__origen__icontains=query_salida)

    #Filtro Inclusivo por Destinos
    if query_destino:
        palabras = query_destino.split()
        filtro_destinos = Q()
        for palabra in palabras:
            filtro_destinos |= Q(paquetedevuelos__vuelo__destino__icontains=palabra)
        paquetes = paquetes.filter(filtro_destinos)

    # fuera los duplicados
    paquetes = paquetes.distinct()

    datos_paquetes = []
    for p in paquetes:
        vuelos_relacionados = PaqueteDeVuelos.objects.filter(paquete=p).select_related('vuelo').order_by('vuelo__fecha_salida')
        datos_paquetes.append({
            'paquete': p,
            'vuelos': [rel.vuelo for rel in vuelos_relacionados]
        })

    return render(request, 'web_clientes/lista_paquetes.html', {
        'datos_paquetes': datos_paquetes,
        'salida_actual': query_salida or '',
        'destino_actual': query_destino or ''
    })