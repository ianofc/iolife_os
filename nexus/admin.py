from django.contrib import admin
from .models import Tribe, Link, NexusGroup

admin.site.register(Tribe)
admin.site.register(Link)

@admin.register(NexusGroup)
class NexusGroupAdmin(admin.ModelAdmin):
    list_display = ('name', 'privacy', 'creator', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    filter_horizontal = ('members', 'admins')