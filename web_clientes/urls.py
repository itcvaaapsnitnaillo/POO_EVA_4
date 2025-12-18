from django.urls import path
from . import views

app_name = 'web_clientes'

urlpatterns = [
    path('reservar/<int:asiento_id>/', views.confirmar_reserva, name='confirmar_reserva'),
    path('mis_reservas/', views.mis_reservar, name='mis_reservas'),
    path('boleto/<int:reserva_id>/', views.detalle_boleto, name='detalle_boleto'),
    path('cancelar_reserva/<int:reserva_id>/', views.cancelar_reserva, name='cancelar_reserva'),
    path('paquetes/', views.lista_paquetes, name='lista_paquetes'),

]