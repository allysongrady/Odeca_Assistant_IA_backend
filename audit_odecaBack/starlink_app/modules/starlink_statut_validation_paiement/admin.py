from django.contrib import admin
from .models import StarlinkStatutValidationPaiement


@admin.register(StarlinkStatutValidationPaiement)
class StarlinkStatutValidationPaiementAdmin(admin.ModelAdmin):
    list_display = ['id', 'description']
    list_filter = ['description']
    search_fields = ['description']
    ordering = ['id']