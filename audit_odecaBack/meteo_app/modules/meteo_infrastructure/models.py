"""
Author: franssen <franssen@mediabox.bi>
description: Models for meteo infrastructure (categorie, type, infrastructure)
Date: 2026-02-16
"""
from django.db import models
from django.utils import timezone

from meteo_app.modules.meteo_infrastructure_type.models import MeteoInfrastructureType
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.collines.models import syst_collines

class MeteoInfrastructure(models.Model):
    infrastructure_id = models.AutoField(primary_key=True)

    code = models.CharField(max_length=50, null=True, blank=True)
    nom = models.CharField(max_length=150, null=False)

    infrastructure_type_id = models.ForeignKey(
        MeteoInfrastructureType,
        on_delete=models.CASCADE,
        db_column='infrastructure_type_id',
        related_name='infrastructures'
    )

    province_id = models.ForeignKey(
        syst_provinces,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='province_id',
        related_name='meteo_infrastructures'
    )

    commune_id = models.ForeignKey(
        syst_communes,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='commune_id',
        related_name='meteo_infrastructures'
    )

    zone_id = models.ForeignKey(
        syst_zones,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='zone_id',
        related_name='meteo_infrastructures'
    )

    colline_id = models.ForeignKey(
        syst_collines,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='colline_id',
        related_name='meteo_infrastructures'
    )

    latitude = models.DecimalField(max_digits=10, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=10, decimal_places=6, null=True, blank=True)

    criticite = models.SmallIntegerField(default=1)
    niveau_risque = models.CharField(max_length=20, null=True, blank=True)

    operateur = models.CharField(max_length=150, null=True, blank=True)
    date_mise_en_service = models.DateField(null=True, blank=True)

    statut = models.BooleanField(default=True)
    observations = models.TextField(null=True, blank=True)

    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'meteo.meteo_infrastructure'
        managed = False
        ordering = ['-infrastructure_id']
        indexes = [
            models.Index(fields=['infrastructure_type_id']),
            models.Index(fields=['province_id']),
            models.Index(fields=['statut']),
            models.Index(fields=['criticite']),
        ]

    def __str__(self):
        return f"{self.nom} ({self.code or 'N/A'})"