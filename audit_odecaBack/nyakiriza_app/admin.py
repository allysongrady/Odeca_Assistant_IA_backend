from django.contrib import admin

# Register your models here.
from .models import Equipement, StatutEquipement, TypeEquipement


@admin.register(TypeEquipement)
class TypeEquipementAdmin(admin.ModelAdmin):
    list_display = ("id", "code", "description")
    search_fields = ("code", "description")


@admin.register(StatutEquipement)
class StatutEquipementAdmin(admin.ModelAdmin):
    list_display = ("id", "libelle")
    search_fields = ("libelle",)


@admin.register(Equipement)
class EquipementAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "type_equipement",
        "numero_serie",
        "device_id",
        "numero_kit",
        "ligne_service",
        "statut",
    )
    search_fields = ("numero_serie", "device_id", "numero_kit", "ligne_service")
    list_filter = ("type_equipement", "statut")
