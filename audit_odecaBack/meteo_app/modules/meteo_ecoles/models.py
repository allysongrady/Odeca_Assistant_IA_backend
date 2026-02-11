# models_meteo_ecoles.py

from django.db import models

class MeteoEcoles(models.Model):
    """Modèle pour la table meteo_ecoles - Données météorologiques des écoles"""
    
    id_ecole = models.AutoField(
        primary_key=True,
        db_column='id_ecole'
    )
    code_ecole = models.IntegerField(
        null=True,
        blank=True,
        db_column='code_ecole'
    )
    secterens = models.CharField(
        max_length=32,
        null=True,
        blank=True,
        db_column='secterens'
    )
    nom_ecole = models.CharField(
        max_length=70,
        null=True,
        blank=True,
        db_column='nom_ecole'
    )
    province_id = models.IntegerField(
        null=True,
        blank=True,
        db_column='province_id'
    )
    commune_id = models.IntegerField(
        null=True,
        blank=True,
        db_column='commune_id'
    )
    zone_id = models.IntegerField(
        null=True,
        blank=True,
        db_column='zone_id'
    )
    colline_id = models.IntegerField(
        null=True,
        blank=True,
        db_column='colline_id'
    )
    latitude = models.CharField(
        max_length=19,
        null=True,
        blank=True,
        db_column='latitude'
    )
    longitude = models.CharField(
        max_length=18,
        null=True,
        blank=True,
        db_column='longitude'
    )

    class Meta:
        db_table = 'meteo_ecoles'

    def __str__(self):
        return f"{self.nom_ecole}"
