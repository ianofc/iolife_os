from django.db import models
from django.conf import settings
from django.utils.text import slugify

class Tribe(models.Model):
    """
    Antigas Comunidades/Hubs.
    """
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    cover = models.ImageField(upload_to='tribes/', null=True, blank=True)
    members = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='tribes')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Link(models.Model):
    """
    Conexões entre usuários (Amigos/Seguidores).
    """
    STATUS_CHOICES = [
        ('pending', 'Pendente'),
        ('active', 'Conectado'),
        ('blocked', 'Bloqueado'),
    ]
    
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='sent_links')
    receiver = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='received_links')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('sender', 'receiver')

    def __str__(self):
        return f"{self.sender} -> {self.receiver} ({self.status})"

class NexusGroup(models.Model):
    """
    Novos Santuários/Grupos Nexus.
    """
    # Identidade
    name = models.CharField("Nome do Santuário", max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField("Propósito", blank=True)
    
    # Visual
    avatar = models.ImageField(upload_to='nexus/avatars/', blank=True, null=True)
    cover = models.ImageField(upload_to='nexus/covers/', blank=True, null=True)
    
    # Configuração
    TYPE_CHOICES = (
        ('public', 'Público - Todos podem ver'),
        ('private', 'Privado - Apenas convidados'),
        ('secret', 'Secreto - Invisível'),
    )
    privacy = models.CharField(max_length=10, choices=TYPE_CHOICES, default='public')
    
    # Hierarquia
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='created_groups')
    members = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='nexus_groups', blank=True)
    admins = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='admin_groups', blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Grupo Nexus"
        verbose_name_plural = "Grupos Nexus"