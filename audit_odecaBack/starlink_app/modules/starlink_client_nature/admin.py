from django.contrib import admin
from .models import StarlinkClientNature


@admin.register(StarlinkClientNature)
class StarlinkClientNatureAdmin(admin.ModelAdmin):
    """
    Configuration de l'interface d'administration pour StarlinkClientNature
    """
    
    list_display = ('id', 'description')
    list_display_links = ('id', 'description')
    search_fields = ('description',)
    list_filter = ('description',)
    ordering = ('id',)
    
    # Pagination
    list_per_page = 25
    
    # Champs en lecture seule
    readonly_fields = ('id',)
    
    # Organisation des champs dans le formulaire
    fieldsets = (
        ('Informations générales', {
            'fields': ('id', 'description')
        }),
    )