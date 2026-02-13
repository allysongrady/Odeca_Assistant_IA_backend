"""
    Author: franssen <franssen@mediabox.bi>
    description: Table des ponts et ouvrages d'art
    Date: 2026-02-13
"""
from django.db import models


class MeteoPonts(models.Model):
    id_pont = models.AutoField(primary_key=True)
    code_pont = models.CharField(max_length=50, null=True, blank=True)
    nom_pont = models.CharField(max_length=100, null=False)
    type_pont = models.CharField(max_length=50, null=True, blank=True)
    riviere = models.CharField(max_length=100, null=True, blank=True)
    longueur_m = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    largeur_m = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    hauteur_m = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    capacite_charge_tonnes = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    etat_pont = models.CharField(max_length=50, null=True, blank=True)
    date_construction = models.DateField(null=True, blank=True)
    derniere_inspection = models.DateField(null=True, blank=True)
    province_id = models.IntegerField(null=True, blank=True)
    commune_id = models.IntegerField(null=True, blank=True)
    zone_id = models.IntegerField(null=True, blank=True)
    colline_id = models.IntegerField(null=True, blank=True)
    latitude = models.CharField(max_length=19, null=True, blank=True)
    longitude = models.CharField(max_length=18, null=True, blank=True)
    status = models.BooleanField(default=True, null=False)
    observations = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'meteo_ponts'
        app_label = 'meteo_app'
        managed = False

    def __str__(self):
        return f"{self.nom_pont} ({self.code_pont or 'N/A'})"
