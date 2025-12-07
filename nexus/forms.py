# ianofc/iolife_os/.../nexus/forms.py

from django import forms
from .models import NexusGroup

class NexusGroupForm(forms.ModelForm):
    class Meta:
        model = NexusGroup
        fields = ['name', 'description', 'privacy', 'avatar', 'cover']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full bg-white/50 border border-gray-200 rounded-xl px-4 py-3 focus:outline-none focus:ring-2 focus:ring-[#6200EA] transition-all placeholder-gray-400',
                'placeholder': 'Nome da sua Comunidade'
            }),
            'description': forms.Textarea(attrs={
                'class': 'w-full bg-white/50 border border-gray-200 rounded-xl px-4 py-3 focus:outline-none focus:ring-2 focus:ring-[#6200EA] transition-all placeholder-gray-400 h-32',
                'placeholder': 'Qual o propósito deste grupo?'
            }),
            'privacy': forms.Select(attrs={
                'class': 'w-full bg-white/50 border border-gray-200 rounded-xl px-4 py-3 focus:outline-none focus:ring-2 focus:ring-[#6200EA]'
            }),
            # Estilização de input de arquivo é complexa, deixamos simples para o CSS lidar ou usamos um label customizado no HTML
            'avatar': forms.FileInput(attrs={'class': 'hidden', 'id': 'id_avatar'}),
            'cover': forms.FileInput(attrs={'class': 'hidden', 'id': 'id_cover'}),
        }