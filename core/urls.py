from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('login.urls')),
    path('inventario/', include('trabajador.urls')),
    path('vuelos/', include('web_clientes.urls')),

]