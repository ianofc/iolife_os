from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required

# --- Autenticação ---

def signup(request):
    """
    Gere o registo de novos utilizadores.
    Se o registo for válido, faz login automático e redireciona para o Flow.
    """
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Login imediato após registo
            return redirect('home')
    else:
        form = UserCreationForm()
    
    return render(request, 'registration/signup.html', {'form': form})

# --- Funcionalidades do Core ---

@login_required
def menu_view(request):
    return render(request, 'core/menu.html')

@login_required
def profile_view(request):
    return render(request, 'core/profile.html')