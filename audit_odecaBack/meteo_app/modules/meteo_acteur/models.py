"""
Author: franssen <franssen@mediabox.bi>
description: Models for acteurs EWS (community / diffusion)
Date: 2026-02-16
"""

from django.db import models
from django.utils import timezone

from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.collines.models import syst_collines

from meteo_app.modules.meteo_type_acteur.models import MeteoTypeActeur
from meteo_app.modules.meteo_diffusion_canal.models import MeteoDiffusionCanal
from meteo_app.modules.meteo_communautaire_roles.models import MeteoCommunautaireRole


class MeteoActeur(models.Model):
    class LanguageCode(models.TextChoices):
        FR = "FR", "Français"
        KIR = "KIR", "Kirundi"

    acteur_id = models.AutoField(primary_key=True)

    nom = models.CharField(max_length=150)
    prenom = models.CharField(max_length=150, null=True, blank=True)
    email = models.CharField(max_length=100, null=True, blank=True)
    prenom = models.CharField(max_length=150)

    email = models.EmailField(max_length=100, null=True, blank=True)
    telephone = models.CharField(max_length=30, null=True, blank=True)

    type_acteur_id = models.ForeignKey(
        MeteoTypeActeur,
        on_delete=models.CASCADE,
        db_column="type_acteur_id",
        related_name="acteurs",
        db_index=True,
    )

    province_id = models.ForeignKey(
        syst_provinces,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="province_id",
        related_name="meteo_acteurs",
        db_index=True,
    )

    commune_id = models.ForeignKey(
        syst_communes,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="commune_id",
        related_name="meteo_acteurs",
        db_index=True,
    )

    zone_id = models.ForeignKey(
        syst_zones,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="zone_id",
        related_name="meteo_acteurs",
        db_index=True,
    )

    colline_id = models.ForeignKey(
        syst_collines,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="colline_id",
        related_name="meteo_acteurs",
        db_index=True,
    )

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)
    canal_id = models.SmallIntegerField(null=True, blank=True)
    langage_code = models.CharField(max_length=10, null=True, blank=True)
    role_id = models.IntegerField(null=True, blank=True)
    canal_id = models.ForeignKey(
        MeteoDiffusionCanal,
        null=True,
        blank=True,
        db_column="canal_id",
        on_delete=models.SET_NULL,     # ✅ recommandé
        related_name="acteurs",
        db_index=True,
    )

    langage_code = models.CharField(
        max_length=5,
        null=True,
        blank=True,
        choices=LanguageCode.choices,
        default=LanguageCode.FR,
        db_index=True,
    )

    role_id = models.ForeignKey(
        MeteoCommunautaireRole,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="role_id",
        related_name="acteurs",
        db_index=True,
    )

    is_active = models.BooleanField(default=True, db_index=True)
    created_at = models.DateTimeField(default=timezone.now, db_index=True)

    class Meta:
        db_table = "meteo_acteur"
        managed = False
        verbose_name = "Acteur météo"
        

    def __str__(self):
        return f"{self.nom} {self.prenom or ''}".strip()
    def __str__(self) -> str:
        return f"{self.nom} {self.prenom}".strip()

    @property
    def full_name(self) -> str:
        return f"{self.nom} {self.prenom}".strip()
