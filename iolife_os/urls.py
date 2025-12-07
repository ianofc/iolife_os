# ianofc/iolife_os/iolife_os/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

# Importação das Views dos Apps
from flow import views as flow_views
from life import views as life_views
from nexus import views as nexus_views
from core import views as core_views

urlpatterns = [
    # --- Administração ---
    path('admin/', admin.site.urls),

    # --- Rota Principal (Flow / Landing) ---
    path('', flow_views.home_view, name='home'),

    # --- Autenticação ---
    # Usa a 'landing.html' como tela de login para manter a identidade visual
    path('login/', auth_views.LoginView.as_view(template_name='landing.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    # Rota de Registo (Agora ATIVA)
    path('signup/', core_views.signup, name='signup'),

    # --- App: CORE (Sistema & Perfil) ---
    path('menu/', core_views.menu_view, name='menu'),
    path('profile/', core_views.profile_view, name='profile'),

    # --- App: LIFE (Gestão Pessoal) ---
    path('life/', life_views.mylife_view, name='mylife'),
    path('mind/', life_views.mind_view, name='mind'),
    path('diary/', life_views.diary_view, name='diary'),

    # --- App: NEXUS (Conexões e Comunidade) ---
    path('messages/', nexus_views.messages_view, name='messages'),
    path('notifications/', nexus_views.notifications_view, name='notifications'),
    path('games/', nexus_views.games_view, name='games'),
    path('marketplace/', nexus_views.marketplace_view, name='marketplace'),
    
    # Rotas de Grupos (Santuários)
    path('nexus/novo/', nexus_views.create_group, name='create_group'),
    path('nexus/<slug:slug>/', nexus_views.group_detail, name='group_detail'),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)