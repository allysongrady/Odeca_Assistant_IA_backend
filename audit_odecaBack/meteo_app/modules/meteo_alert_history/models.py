"""
    Author: Generated
    description: Historique des alertes météo
    Date: 2026-02-16
"""
from django.db import models
from django.utils import timezone


class MeteoAlertHistory(models.Model):
    id = models.AutoField(primary_key=True)
    
    # Relations
    indicator_measure_id = models.IntegerField(null=True, blank=True)
    province_id = models.IntegerField(null=True, blank=True)
    commune_id = models.IntegerField(null=True, blank=True)
    zone_id = models.IntegerField(null=True, blank=True)
    colline_id = models.IntegerField(null=True, blank=True)
    admin_id = models.IntegerField(null=True, blank=True)
    alert_id = models.IntegerField(null=True, blank=True)
    meteo_status_action_id = models.IntegerField(null=True, blank=True, default=1)
    indicator_type_source_id = models.IntegerField(null=True, blank=True)
    
    # Données
    level = models.CharField(max_length=20, null=False, blank=False)
    comment = models.TextField(null=True, blank=True)
    
    # Dates
    effective_from = models.DateTimeField(null=False, blank=False, default=timezone.now)
    effective_to = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'meteo"."meteo_alert_history'
        verbose_name = 'Historique Alerte Météo'
        verbose_name_plural = 'Historiques Alertes Météo'
        indexes = [
            models.Index(fields=['level'], name='idx_alert_history_level'),
            models.Index(fields=['indicator_measure_id'], name='idx_alert_history_measure'),
            models.Index(fields=['province_id'], name='idx_alert_history_province'),
            models.Index(fields=['meteo_status_action_id'], name='idx_alert_history_status'),
        ]

    def __str__(self):
        return f"Alert History {self.id} - Level: {self.level}"
