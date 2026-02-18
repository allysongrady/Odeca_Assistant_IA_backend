"""
Author: Franssen <franssen@mediabox.bi>
description: Model for MeteoFieldRequest
Date: 2026-02-17
"""
from django.db import models
from django.utils import timezone
from django.contrib.postgres.fields import ArrayField

from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure
from meteo_app.modules.meteo_acteur.models import MeteoActeur
from localisation_app.modules.zones.models import syst_zones


class MeteoFieldRequest(models.Model):
    id = models.AutoField(primary_key=True)

    # actor_id = models.ForeignKey(
    #     MeteoActeur,  
    #     on_delete=models.SET_NULL,
    #     null=True, blank=True,
    #     db_column="actor_id",
    #     related_name="field_requests",
    # )

    actor_id = models.IntegerField(
        db_column="actor_id",
        null=True,
        blank=True
    )

    meteo_indicator_measure_id = models.ForeignKey(
        MeteoIndicatorMeasure,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="meteo_indicator_measure_id",
        related_name="field_requests",
    )

    zone_id = models.ForeignKey(
        syst_zones,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="zone_id",
        related_name="field_requests",
    )

    pilier = models.SmallIntegerField(default=0)  # 0: No,1: Pilier,2: Pilier + Notification etc ...

    formats = ArrayField(models.CharField(max_length=20), default=list, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'meteo"."meteo_confir_visite_terrain_actor'
        managed = False
        ordering = ["-id"]

    def __str__(self):
        return f"FieldRequest({self.id}) measure={self.meteo_indicator_measure_id_id} actor={self.actor_id_id}"