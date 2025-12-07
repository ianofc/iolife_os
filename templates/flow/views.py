# flow/views.py
from django.shortcuts import render, redirect

def home(request):
    # Se o utilizador NÃO está autenticado, mostra a Landing Page (Capa)
    if not request.user.is_authenticated:
        return render(request, 'landing.html')
    
    # Se JÁ está autenticado, carrega o sistema (Flow)
    return render(request, 'flow/home.html', {
        # teus contextos do flow aqui (ex: tasks, events, etc)
    })