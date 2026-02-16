"""
    Author: franssen <franssen@mediabox.bi>
    description: Table des hôpitaux et CDS
    Date: 2026-02-13
"""
from django.db import models


class MeteoHopitalCds(models.Model):
    id = models.AutoField(primary_key=True)
    nom_fosa = models.CharField(max_length=57, null=True, blank=True)
    province_id = models.IntegerField(null=True, blank=True)
    commune_id = models.IntegerField(null=True, blank=True)
    zone_id = models.IntegerField(null=True, blank=True)
    colline_id = models.IntegerField(null=True, blank=True)
    lat = models.CharField(max_length=19, null=True, blank=True)
    lon = models.CharField(max_length=18, null=True, blank=True)

    class Meta:
        db_table = 'meteo_hopital_cds'
        app_label = 'meteo_app'
        managed = False

    def __str__(self):
        return f"{self.nom_fosa or 'Inconnu'}"
