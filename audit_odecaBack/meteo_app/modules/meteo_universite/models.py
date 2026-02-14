"""
    Author: franssen <franssen@mediabox.bi>
    description: Table des universités et établissements d'enseignement supérieur
    Date: 2026-02-13
"""
from django.db import models


class MeteoUniversite(models.Model):
    id_universite = models.AutoField(primary_key=True)
    code_universite = models.CharField(max_length=50, null=True, blank=True)
    nom_universite = models.CharField(max_length=150, null=False)
    sigle = models.CharField(max_length=20, null=True, blank=True)
    type_etablissement = models.CharField(max_length=50, null=True, blank=True)
    secteur = models.CharField(max_length=50, null=True, blank=True)
    date_creation = models.DateField(null=True, blank=True)
    nombre_etudiants = models.IntegerField(null=True, blank=True)
    nombre_facultes = models.IntegerField(null=True, blank=True)
    adresse = models.CharField(max_length=200, null=True, blank=True)
    telephone = models.CharField(max_length=20, null=True, blank=True)
    email = models.CharField(max_length=100, null=True, blank=True)
    site_web = models.CharField(max_length=100, null=True, blank=True)
    province_id = models.IntegerField(null=True, blank=True)
    commune_id = models.IntegerField(null=True, blank=True)
    zone_id = models.IntegerField(null=True, blank=True)
    colline_id = models.IntegerField(null=True, blank=True)
    latitude = models.CharField(max_length=19, null=True, blank=True)
    longitude = models.CharField(max_length=18, null=True, blank=True)
    status = models.BooleanField(default=True, null=False)
    observations = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'meteo_universite'
        app_label = 'meteo_app'
        managed = False

    def __str__(self):
        return f"{self.nom_universite} ({self.sigle or 'N/A'})"
