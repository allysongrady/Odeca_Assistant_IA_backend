"""
Author: Generated
description: Admin for reponse_besoin
Date: 2026-02-17
"""

from django.contrib import admin
from .models import ReponseBesoin


@admin.register(ReponseBesoin)
class ReponseBesoinAdmin(admin.ModelAdmin):
    list_display = ['id', 'id_remonte', 'id_besoin', 'created_at']
    list_filter = ['created_at']
    search_fields = ['id_remonte', 'id_besoin']
    ordering = ['-created_at']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Relations', {
            'fields': ('id_remonte', 'id_besoin')
        }),
        ('Métadonnées', {
            'fields': ('created_at',)
        }),
    )
