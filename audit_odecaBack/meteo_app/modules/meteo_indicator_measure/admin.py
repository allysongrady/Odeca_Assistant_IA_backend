"""
    Author: Generated
    description: Configuration admin pour les mesures d'indicateurs météo
    Date: 2026-02-15
"""
from django.contrib import admin
from .models import MeteoIndicatorMeasure
from meteo_app.modules.meteo_alert_history.models import MeteoAlertHistory


@admin.register(MeteoIndicatorMeasure)
class MeteoIndicatorMeasureAdmin(admin.ModelAdmin):
    """Configuration de l'interface admin pour les mesures"""
    
    list_display = [
        'id',
        'indicator_id',
        'measured_at',
        'quality',
        'province_id',
        'commune_id',
        'rain1hmm',
        'rain3hmm',
        'observername',
        'localauthorityvalidated',
        'created_at',
    ]
    
    list_filter = [
        'quality',
        'localauthorityvalidated',
        'waterreacheshouses',
        'roadcut',
        'measured_at',
        'created_at',
    ]
    
    search_fields = [
        'observername',
        'observerorg',
        'meteocomment',
        'hydrocomment',
        'impactcomment',
        'deviceid',
    ]
    
    readonly_fields = ['id', 'created_at']
    
    fieldsets = (
        ('Informations de base', {
            'fields': (
                'id',
                'indicator_id',
                'indicator_type_source_id',
                'meteo_status_action_id',
                'quality',
            )
        }),
        ('Localisation', {
            'fields': (
                'province_id',
                'commune_id',
                'zone_id',
                'colline_id',
                'latitude',
                'longitude',
            )
        }),
        ('Dates et temps', {
            'fields': (
                'measured_at',
                'start',
                'end',
                'today',
                'observeddate',
                'created_at',
            )
        }),
        ('Observateur', {
            'fields': (
                'deviceid',
                'observername',
                'observerorg',
            )
        }),
        ('Données de pluie 1h', {
            'fields': (
                'rain1hmode',
                'rain1hmm',
                'rain1hintensity',
                'rain1hvaluemm',
            ),
            'classes': ('collapse',),
        }),
        ('Données de pluie 3h', {
            'fields': (
                'rain3hmode',
                'rain3hmm',
                'rain3hintensity',
                'rain3hvaluemm',
            ),
            'classes': ('collapse',),
        }),
        ('Données météo', {
            'fields': (
                'wind',
                'meteocomment',
            )
        }),
        ('Données hydrologiques', {
            'fields': (
                'waterlevelclass',
                'watermarkcm',
                'riverrise30m',
                'waterreacheshouses',
                'roadcut',
                'hydrocomment',
            ),
            'classes': ('collapse',),
        }),
        ('Impacts humanitaires', {
            'fields': (
                'householdsaffected',
                'peopledisplaced',
                'injured',
                'deaths',
                'impactcomment',
            )
        }),
        ('Médias', {
            'fields': (
                'photo1',
                'photo2',
                'audionote',
                'videoclip',
            ),
            'classes': ('collapse',),
        }),
        ('Validation', {
            'fields': (
                'localauthorityvalidated',
                'authorityname',
                'proposedindicatorlevel',
            )
        }),
    )
    
    date_hierarchy = 'measured_at'
    
    ordering = ['-measured_at']
    
    list_per_page = 50
    
    actions = ['validate_measures', 'mark_as_pending']
    
    def validate_measures(self, request, queryset):
        """Action pour valider plusieurs mesures"""
        updated = queryset.update(localauthorityvalidated=True)
        self.message_user(request, f'{updated} mesure(s) validée(s) avec succès.')
    validate_measures.short_description = "Valider les mesures sélectionnées"
    
    def mark_as_pending(self, request, queryset):
        """Action pour marquer comme en attente"""
        updated = queryset.update(localauthorityvalidated=False)
        self.message_user(request, f'{updated} mesure(s) marquée(s) en attente.')
    mark_as_pending.short_description = "Marquer en attente de validation"



@admin.register(MeteoAlertHistory)
class MeteoAlertHistoryAdmin(admin.ModelAdmin):
    """Configuration de l'interface admin pour l'historique des alertes"""
    
    list_display = [
        'id',
        'indicator_measure_id',
        'level',
        'province_id',
        'commune_id',
        'effective_from',
        'effective_to',
        'created_at',
    ]
    
    list_filter = [
        'level',
        'meteo_status_action_id',
        'effective_from',
        'created_at',
    ]
    
    search_fields = [
        'comment',
        'level',
    ]
    
    readonly_fields = ['id', 'created_at']
    
    fieldsets = (
        ('Informations de base', {
            'fields': (
                'id',
                'indicator_measure_id',
                'alert_id',
                'level',
                'meteo_status_action_id',
            )
        }),
        ('Localisation', {
            'fields': (
                'province_id',
                'commune_id',
                'zone_id',
                'colline_id',
            )
        }),
        ('Contexte', {
            'fields': (
                'admin_id',
                'indicator_type_source_id',
                'comment',
            )
        }),
        ('Temporalité', {
            'fields': (
                'effective_from',
                'effective_to',
                'created_at',
            )
        }),
    )
    
    date_hierarchy = 'created_at'
    
    ordering = ['-created_at']
    
    list_per_page = 50
    
    actions = ['close_alerts']
    
    def close_alerts(self, request, queryset):
        """Action pour fermer plusieurs alertes"""
        from django.utils import timezone
        updated = queryset.filter(effective_to__isnull=True).update(effective_to=timezone.now())
        self.message_user(request, f'{updated} alerte(s) fermée(s) avec succès.')
    close_alerts.short_description = "Fermer les alertes sélectionnées"
