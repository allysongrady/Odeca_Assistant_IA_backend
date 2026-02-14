"""
    Author: franssen <franssen@mediabox.bi>
    description: Table des marchés
    Date: 2026-02-13
"""
from django.db import models


class MeteoMarches(models.Model):
    marche_id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=100, null=False)
    status = models.BooleanField(default=True, null=False)
    date_fin_prix = models.DateField(null=True, blank=True)
    latitude = models.CharField(max_length=100, default='-1', null=False)
    longitude = models.CharField(max_length=100, default='-1', null=False)
    telephone = models.IntegerField(null=True, blank=True)
    province_id = models.IntegerField(null=True, blank=True)
    commune_id = models.IntegerField(null=True, blank=True)
    zone_id = models.IntegerField(null=True, blank=True)
    colline_id = models.IntegerField(default=0, null=False)

    class Meta:
        db_table = 'meteo_marches'
        app_label = 'meteo_app'
        managed = False

    def __str__(self):
        return f"{self.description}"
