from django.urls import path
from . import views

app_name = 'trabajador'

urlpatterns = [
    path('vuelos/', views.lista_vuelos, name='lista_vuelos'),
    path('vuelos/<uuid:vuelo_id>/', views.detalle_vuelo, name='detalle_vuelo'),
    path('reporte-ventas/', views.reporte_ventas, name='reporte_ventas'),
]