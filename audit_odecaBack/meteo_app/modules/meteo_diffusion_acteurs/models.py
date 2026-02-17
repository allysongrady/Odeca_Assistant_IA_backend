"""
Author: franssen <franssen@mediabox.bi>
description: Table des acteurs de diffusion (SMS, Email, Notification, etc.)
Date: 2026-02-16
"""
from django.db import models

from meteo_app.modules.meteo_type_acteur.models import MeteoTypeActeur
from localisation_app.modules.collines.models import syst_collines
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.communes.models import syst_communes
from meteo_app.modules.meteo_diffusion_canal.models import MeteoDiffusionCanal


class MeteoDiffusionActeurs(models.Model):
    acteur_id = models.BigAutoField(primary_key=True, db_column="acteur_id")

    type_acteur_id = models.ForeignKey(MeteoTypeActeur, null=False, blank=False, db_column="type_acteur_id", on_delete=models.CASCADE, related_name="diffusion_acteurs_type")
    canal_id = models.ForeignKey(MeteoDiffusionCanal, null=True, blank=True, db_column="canal_id", on_delete=models.SET_NULL, related_name="diffusion_acteurs_canal")

    nom = models.CharField(max_length=255, null=False, db_column="nom")
    prenom = models.CharField(max_length=255, null=False, db_column="prenom")

    email = models.CharField(max_length=255, null=True, blank=True, db_column="email")
    telephone = models.CharField(max_length=50, null=False, db_column="telephone")

    province_id = models.ForeignKey(syst_provinces, null=True, blank=True, db_column="province_id", on_delete=models.SET_NULL, related_name="diffusion_acteurs_province")
    commune_id = models.ForeignKey(syst_communes, null=True, blank=True, db_column="commune_id", on_delete=models.SET_NULL, related_name="diffusion_acteurs_commune")
    zone_id = models.ForeignKey(syst_zones, null=True, blank=True, db_column="zone_id", on_delete=models.SET_NULL, related_name="diffusion_acteurs_zone")
    colline_id = models.ForeignKey(syst_collines, null=True, blank=True, db_column="colline_id", on_delete=models.SET_NULL, related_name="diffusion_acteurs_colline")

    date_created = models.DateTimeField(null=True, blank=True, db_column="date_created")

    class Meta:
        db_table = "meteo_diffusion_acteurs"
        app_label = "meteo_app"
        managed = False

    def __str__(self):
        return f"{self.nom} {self.prenom} - {self.telephone}"
