"""
    Author: franssen <franssen@mediabox.bi>
    description: Table parent : meteo_alert
    Date: 2026-02-13
"""

from django.db import models

from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure

class MeteoAlert(models.Model):
    id = models.AutoField(primary_key=True)
    # meteo_indicator_measure_id = models.ForeignKey(
    #     MeteoIndicatorMeasure,
    #     on_delete=models.SET_NULL,
    #     null=True,
    #     db_column="meteo_indicator_measure_id",
    #     related_name="alerts",
    # )
    code = models.CharField(max_length=50, unique=True)
    label = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(null=True, blank=True)
    meteo_indicator_measure_id = models.IntegerField(null=True, blank=True)
    statut = models.IntegerField(default=0)  # 0: en attente, 1: analysé, 2: validé, 3: diffusé, 4: response
    type = models.CharField(max_length=255, null=True, blank=True)  # ALERTE, VIGILANCE, etc.

    class Meta:
        db_table = 'meteo"."meteo_alert'
        managed = False
        verbose_name = "Meteo Alert"
        verbose_name_plural = "Meteo Alerts"

    def __str__(self):
        return f"{self.code} - {self.label}"