# nexus/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.nexus_home, name='nexus_home'),
    path('create/', views.create_group, name='create_group'),
]