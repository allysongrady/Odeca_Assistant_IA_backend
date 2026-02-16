"""
    Author: franssen <franssen@mediabox.bi>
    description: Table des districts météo
    Date: 2026-02-13
"""
from django.db import models

from meteo_app.modules.syst_provinces.models import syst_provinces


class MeteoDistrict(models.Model):
    district_id = models.AutoField(primary_key=True)
    nom_district = models.CharField(max_length=100, null=False)
    adresse = models.CharField(max_length=255, null=False)
    latitude = models.CharField(max_length=30, null=False)
    longitude = models.CharField(max_length=30, null=False)
    nom_responsable = models.CharField(max_length=30, null=False)
    email = models.CharField(max_length=50, null=False)
    tel1 = models.CharField(max_length=20, null=False)
    tel2 = models.CharField(max_length=20, null=False)
    is_beneficiaire = models.SmallIntegerField(default=0, null=False)
    comment = models.TextField(null=False)
    province_id = models.ForeignKey(syst_provinces, on_delete=models.SET_NULL, null=True, blank=True, db_column='province_id')

    is_covid = models.IntegerField(default=0, null=False)

    class Meta:
        db_table = 'meteo_district'
        app_label = 'meteo_app'
        managed = False

    def __str__(self):
        return f"{self.district_id} - {self.nom_district}"
