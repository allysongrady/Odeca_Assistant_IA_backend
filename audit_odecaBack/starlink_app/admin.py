from django.contrib import admin
from .modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement

@admin.register(StarlinkClientKitAbonnement)
class StarlinkClientKitAbonnementAdmin(admin.ModelAdmin):
    list_display = ['id', 'code_client', 'service_line', 'site', 'type_kit', 'type_abonnement']
    list_filter = ['type_kit', 'type_abonnement']
    search_fields = ['code_client', 'service_line', 'site']
    ordering = ['id']