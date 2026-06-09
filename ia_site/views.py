from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def landing(request):
    return render(request, 'ia_site/landing.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    
    return render(request, 'ia_site/login.html')


@login_required
def dashboard(request):
    return render(request, 'ia_site/dashboard.html')


@login_required
def ia_definition(request):
    return render(request, 'ia_site/ia_definition.html')


@login_required
def neural_networks(request):
    return render(request, 'ia_site/neural_networks.html')


@login_required
def network_types(request):
    return render(request, 'ia_site/network_types.html')
