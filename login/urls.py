from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'login'

urlpatterns = [
    path('entrar/', auth_views.LoginView.as_view(template_name='login/login.html'), name='login'),
    path('salir/', auth_views.LogoutView.as_view(), name='logout'),
    
    path('redireccionar/', views.redireccionar_usuario, name='redireccionar'),
    
    path('registro/', views.registro_cliente, name='registro'),
]