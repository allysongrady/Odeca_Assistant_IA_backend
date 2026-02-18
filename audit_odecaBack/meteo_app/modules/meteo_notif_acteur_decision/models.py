"""
Author: Franssen <franssen@mediabox.bi>
description: Model for MeteoNotifActeurDecision
Date: 2026-02-16
"""
from django.db import models

from meteo_app.modules.meteo_acteur.models import MeteoActeur
from meteo_app.modules.meteo_diffusion_canal.models import MeteoDiffusionCanal
from localisation_app.modules.zones.models import syst_zones
from meteo_app.modules.meteo_alert_decisions.models import MeteoAlertDecision


class MeteoNotifActeurDecision(models.Model):
    id = models.AutoField(primary_key=True)

    alert_id = models.ForeignKey(
        MeteoAlertDecision,
        on_delete=models.CASCADE,
        db_column="alert_decision_id",
        related_name="notif_acteur_decisions",
    )

    zone_id = models.ForeignKey(
        syst_zones,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="zone_id",
        related_name="notif_acteur_decisions",
    )

    acteur_id = models.ForeignKey(
        MeteoActeur,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="acteur_id",
        related_name="notif_acteur_decisions",
    )

    canal_id = models.ForeignKey(
        MeteoDiffusionCanal,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="canal_id",
        related_name="notif_acteur_decisions",
    )

    langage_code = models.CharField(max_length=10)
    is_pilier = models.SmallIntegerField(default=0)  # 0: No,1: Pilier,2: Pilier + Notification
    comment = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'meteo"."meteo_notif_acteur_decision'
        managed = False
        ordering = ["-id"]
        verbose_name = "Notification Acteur Decision"
        verbose_name_plural = "Notifications Acteur Decision"

    def __str__(self):
        return f"NotifDecision({self.id})"
