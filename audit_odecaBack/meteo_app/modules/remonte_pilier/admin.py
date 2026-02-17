"""
Author: Generated
description: Admin for remonte_pilier
Date: 2026-02-17
"""

from django.contrib import admin
from .models import RemontePilier


@admin.register(RemontePilier)
class RemontePilierAdmin(admin.ModelAdmin):
    list_display = ['id', 'code_alerte', 'id_type', 'id_acteur', 'nombre', 'created_at']
    list_filter = ['id_type', 'created_at']
    search_fields = ['commentaire', 'path']
    ordering = ['-created_at']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Informations principales', {
            'fields': ('id_type', 'code_alerte', 'id_acteur', 'nombre')
        }),
        ('Détails', {
            'fields': ('path', 'commentaire')
        }),
        ('Métadonnées', {
            'fields': ('created_at',)
        }),
    )
