"""
    Author: franssen <franssen@mediabox.bi>
    description: Table des routes et infrastructures routières
    Date: 2026-02-13
"""
from django.db import models


class MeteoRoutes(models.Model):
    id_route = models.AutoField(primary_key=True)
    code_route = models.CharField(max_length=50, null=True, blank=True)
    nom_route = models.CharField(max_length=100, null=False)
    type_route = models.CharField(max_length=50, null=True, blank=True)
    longueur_km = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    etat_route = models.CharField(max_length=50, null=True, blank=True)
    date_construction = models.DateField(null=True, blank=True)
    derniere_rehabilitation = models.DateField(null=True, blank=True)
    province_id = models.IntegerField(null=True, blank=True)
    commune_id = models.IntegerField(null=True, blank=True)
    zone_id = models.IntegerField(null=True, blank=True)
    colline_id = models.IntegerField(null=True, blank=True)
    latitude_debut = models.CharField(max_length=19, null=True, blank=True)
    longitude_debut = models.CharField(max_length=18, null=True, blank=True)
    latitude_fin = models.CharField(max_length=19, null=True, blank=True)
    longitude_fin = models.CharField(max_length=18, null=True, blank=True)
    status = models.BooleanField(default=True, null=False)
    observations = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'meteo_routes'
        app_label = 'meteo_app'
        managed = False

    def __str__(self):
        return f"{self.nom_route} ({self.code_route or 'N/A'})"
