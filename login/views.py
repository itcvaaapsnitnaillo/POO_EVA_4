from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegistroClienteForm

def redireccionar_usuario(request):

    if request.user.is_staff:
        return redirect('trabajador:lista_vuelos')
    else:
        return redirect('trabajador:lista_vuelos')

def registro_cliente(request):
    if request.method == 'POST':
        form = RegistroClienteForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Lo logueamos automáticamente al registrarse
            return redirect('login:redireccionar')
    else:
        form = RegistroClienteForm()
    return render(request, 'login/registro.html', {'form': form})