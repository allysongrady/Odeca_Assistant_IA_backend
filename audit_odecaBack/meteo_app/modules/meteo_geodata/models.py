"""
    Author: franssen <franssen@mediabox.bi>
    description: Table des données géographiques météo
    Date: 2026-02-13
"""
from django.db import models


class MeteoGeoData(models.Model):
    id_geodata = models.AutoField(primary_key=True)
    description = models.CharField(max_length=200, null=False)
    ref = models.CharField(max_length=200, null=False)

    class Meta:
        db_table = 'meteo_geodata'
        app_label = 'meteo_app'
        managed = False

    def __str__(self):
        return f"{self.ref} - {self.description}"
