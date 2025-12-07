from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def mylife_view(request):
    return render(request, 'life/dashboard.html')

@login_required
def mind_view(request):
    return render(request, 'life/mind.html')

@login_required
def diary_view(request):
    return render(request, 'life/diary.html')