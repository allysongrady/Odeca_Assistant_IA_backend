from django.contrib import admin
from .modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from .modules.starlink_statut_validation_paiement.models import StarlinkStatutValidationPaiement

@admin.register(StarlinkClientKitAbonnement)
class StarlinkClientKitAbonnementAdmin(admin.ModelAdmin):
    list_display = ['id', 'code_client', 'service_line', 'site', 'type_kit', 'type_abonnement']
    list_filter = ['type_kit', 'type_abonnement']
    search_fields = ['code_client', 'service_line', 'site']
    ordering = ['id']

@admin.register(StarlinkStatutValidationPaiement)
class StarlinkStatutValidationPaiementAdmin(admin.ModelAdmin):
    list_display = ['id', 'description']
    list_filter = ['description']
    search_fields = ['description']
    ordering = ['id']