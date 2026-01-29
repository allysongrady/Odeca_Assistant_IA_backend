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
    
    def has_delete_permission(self, request, obj=None):
        """
        Personnaliser les permissions de suppression si nécessaire
        """
        # Exemple: empêcher la suppression si des clients sont liés
        if obj:
            # if hasattr(obj, 'starlinkclient_set') and obj.starlinkclient_set.exists():
            #     return False
            pass
        return super().has_delete_permission(request, obj)