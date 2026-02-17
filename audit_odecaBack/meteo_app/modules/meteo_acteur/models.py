"""
Author: franssen <franssen@mediabox.bi>
description: Models for acteurs EWS
Date: 2026-02-16
"""

from django.db import models
from django.utils import timezone

from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.collines.models import syst_collines
from meteo_app.modules.meteo_type_acteur.models import MeteoTypeActeur


class MeteoActeur(models.Model):
    acteur_id = models.AutoField(primary_key=True)

    nom = models.CharField(max_length=150)
    prenom = models.CharField(max_length=150, null=True, blank=True)
    email = models.CharField(max_length=100, null=True, blank=True)
    telephone = models.CharField(max_length=30, null=True, blank=True)

    type_acteur_id = models.ForeignKey(
        MeteoTypeActeur,
        on_delete=models.CASCADE,
        db_column="type_acteur_id",
        related_name="acteurs"
    )

    province_id = models.ForeignKey(
        syst_provinces,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="province_id"
    )

    commune_id = models.ForeignKey(
        syst_communes,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="commune_id"
    )

    zone_id = models.ForeignKey(
        syst_zones,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="zone_id"
    )

    colline_id = models.ForeignKey(
        syst_collines,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="colline_id"
    )

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)
    canal_id = models.SmallIntegerField(null=True, blank=True)
    langage_code = models.CharField(max_length=10, null=True, blank=True)
    role_id = models.IntegerField(null=True, blank=True)

    class Meta:
        db_table = "meteo_acteur"
        managed = False
        ordering = ["-acteur_id"]

    def __str__(self):
        return f"{self.nom} {self.prenom or ''}".strip()