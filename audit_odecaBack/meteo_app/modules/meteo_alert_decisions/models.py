"""
Author: franssen <franssen@mediabox.bi>
description: Model for meteo_alert_decisions
Date: 2026-02-16
"""
from django.db import models
from django.utils import timezone

from gestionUtilisateur.models import admin_user
from localisation_app.modules.zones.models import syst_zones
from meteo_app.modules.meteo_acteur.models import MeteoActeur
from meteo_app.modules.meteo_alert.models import MeteoAlert
from meteo_app.modules.status_action.models import MeteoStatusAction

class MeteoAlertDecision(models.Model):
    id = models.AutoField(primary_key=True)

    acteur_id = models.ForeignKey(
        MeteoActeur,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="acteur_id",
        related_name="alert_decisions",
    )

    user_id = models.ForeignKey(
        admin_user,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="user_id",
        related_name="alert_decisions",
    ),

    zone_id = models.ForeignKey(
        syst_zones,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="zone_id",
        related_name="alert_decisions",
    ),

    alert_id = models.ForeignKey(
        MeteoAlert,
        on_delete=models.SET_NULL,
        null=True,
        db_column="alert_id",
        related_name="decisions",
    )

    meteo_status_action_id = models.ForeignKey(
        MeteoStatusAction,
        on_delete=models.SET_NULL,
        null=True,
        db_column="meteo_status_action_id",
        related_name="alert_decisions",
    )

    is_pilier = models.SmallIntegerField(default=0)  # 0: non, 1: pilier, 2: pilier + notification

    comment = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'meteo"."meteo_alert_decisions'
        managed = False
        ordering = ["-id"]
        indexes = [
            models.Index(fields=["alert_id"]),
            models.Index(fields=["acteur_id"]),
            # models.Index(fields=["user_id"]),
            models.Index(fields=["meteo_status_action_id"]),
        ]

    def __str__(self):
        return f"Decision({self.id}) alert={self.alert_id_id} acteur={self.acteur_id_id} user={self.user_id_id}"