from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import NexusGroup
from .forms import NexusGroupForm

# --- Views de Comunidade (Grupos) ---
@login_required
def create_group(request):
    if request.method == 'POST':
        form = NexusGroupForm(request.POST, request.FILES)
        if form.is_valid():
            group = form.save(commit=False)
            group.creator = request.user
            group.save()
            group.members.add(request.user)
            group.admins.add(request.user)
            return redirect('group_detail', slug=group.slug)
    else:
        form = NexusGroupForm()
    return render(request, 'nexus/create_group.html', {'form': form})

def group_detail(request, slug):
    group = get_object_or_404(NexusGroup, slug=slug)
    is_member = request.user in group.members.all()
    if group.privacy == 'private' and not is_member:
        return render(request, 'nexus/locked.html', {'group': group})
    return render(request, 'nexus/group_detail.html', {'group': group, 'is_member': is_member})

# --- Views do Menu Nexus ---
@login_required
def messages_view(request):
    return render(request, 'nexus/messages.html')

@login_required
def notifications_view(request):
    return render(request, 'nexus/notifications.html')

@login_required
def games_view(request):
    return render(request, 'nexus/games.html')

@login_required
def marketplace_view(request):
    return render(request, 'nexus/marketplace.html')