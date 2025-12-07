from django.shortcuts import render
from .models import Log

def home_view(request):
    if not request.user.is_authenticated:
        return render(request, 'landing.html')
    
    # Se logado, mostra o Flow
    logs = Log.objects.all().order_by('-created_at')
    return render(request, 'flow/home.html', {'logs': logs})