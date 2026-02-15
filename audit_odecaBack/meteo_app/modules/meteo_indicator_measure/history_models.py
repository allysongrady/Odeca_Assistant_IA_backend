"""
    Author: Generated
    description: Modèle pour l'historique des alertes météo
    Date: 2026-02-15
"""
from django.db import models
from django.utils import timezone


class MeteoAlertHistory(models.Model):
    """Historique des alertes météo liées aux mesures"""
    
    id = models.AutoField(primary_key=True)
    
    # Référence à la mesure
    indicator_measure_id = models.IntegerField(null=True, blank=True)
    
    # Localisation (noms de colonnes en MAJUSCULES dans la base)
    province_id = models.IntegerField(null=True, blank=True, db_column='province_id')
    commune_id = models.IntegerField(null=True, blank=True, db_column='commune_id')
    zone_id = models.IntegerField(null=True, blank=True, db_column='zone_id')
    colline_id = models.IntegerField(null=True, blank=True, db_column='colline_id')
    
    # Références
    admin_id = models.IntegerField(null=True, blank=True)
    alert_id = models.IntegerField(null=True, blank=True)
    
    # État de l'alerte
    level = models.CharField(max_length=20)
    meteo_status_action_id = models.IntegerField(default=1)
    
    # Contexte
    indicator_type_source_id = models.IntegerField(null=True, blank=True)
    comment = models.TextField(null=True, blank=True)
    
    # Temporalité
    effective_from = models.DateTimeField(default=timezone.now)
    effective_to = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        db_table = 'meteo"."meteo_alert_history'
        verbose_name = 'Historique Alerte Météo'
        verbose_name_plural = 'Historiques Alertes Météo'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['indicator_measure_id']),
            models.Index(fields=['alert_id']),
            models.Index(fields=['province_id']),
            models.Index(fields=['commune_id']),
            models.Index(fields=['level']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"Alerte {self.level} - Mesure {self.indicator_measure_id} - {self.created_at}"
