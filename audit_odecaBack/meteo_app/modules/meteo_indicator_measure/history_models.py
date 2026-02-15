"""
    Author: Generated
    description: Modèle pour l'historique des alertes météo
    Date: 2026-02-15
"""
from django.db import models
from django.utils import timezone

from meteo_app.modules.status_action.models import MeteoStatusAction
from meteo_app.modules.type_source.models import MeteoIndicatorTypeSource
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from meteo_app.modules.alert.models import MeteoAlert
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.collines.models import syst_collines
from localisation_app.modules.zones.models import syst_zones
from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure
from localisation_app.modules.provinces.models import syst_provinces


class MeteoAlertHistory(models.Model):
    """Historique des alertes météo liées aux mesures"""
    
    id = models.AutoField(primary_key=True)
    
    # Référence à la mesure
    # models.ForeignKey(
    #     sgrh_prof_users, on_delete=models.CASCADE, related_name='notifications')
    indicator_measure_id = models.ForeignKey(MeteoIndicatorMeasure, on_delete=models.CASCADE, db_column='indicator_measure_id')
    
    # Localisation (noms de colonnes en MAJUSCULES dans la base)
    province_id = models.ForeignKey(syst_provinces, on_delete=models.SET_NULL, null=True, blank=True, db_column='province_id')
    commune_id = models.ForeignKey(syst_communes, on_delete=models.SET_NULL, null=True, blank=True, db_column='commune_id')
    zone_id = models.ForeignKey(syst_zones, on_delete=models.SET_NULL, null=True, blank=True, db_column='zone_id')
    # syst_collines
    colline_id = models.ForeignKey(syst_collines, on_delete=models.SET_NULL, null=True, blank=True, db_column='colline_id')
    
    # Références
    admin_id = models.ForeignKey(admin_user_new, on_delete=models.SET_NULL, null=True, blank=True, db_column='admin_id')
    alert_id = models.ForeignKey(MeteoAlert, on_delete=models.SET_NULL, null=True, blank=True, db_column='alert_id')
    
    # État de l'alerte
    level = models.CharField(max_length=20)
    meteo_status_action_id = models.ForeignKey(MeteoStatusAction, on_delete=models.SET_NULL, null=True, blank=True, db_column='meteo_status_action_id')
    
    # Contexte
    indicator_type_source_id = models.ForeignKey(MeteoIndicatorTypeSource, on_delete=models.SET_NULL, null=True, blank=True, db_column='indicator_type_source_id')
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
