# models.py
from django.db import models
from django.utils import timezone


class MeteoHangar(models.Model):
    """Modèle pour la table meteo_hangar - Données météorologiques des hangars"""
    
    hangar_id = models.AutoField(primary_key=True, db_column='hangar_id')
    nom_hangar = models.CharField(
        max_length=64,
        null=True,
        blank=True,
        db_column='nom_hangar'
    )
    longitude = models.CharField(
        max_length=17,
        null=True,
        blank=True,
        db_column='longitude'
    )
    latitude = models.CharField(
        max_length=18,
        null=True,
        blank=True,
        db_column='latitude'
    )
    colline_id = models.IntegerField(
        null=True,
        blank=True,
        db_column='colline_id'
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

    class Meta:
        db_table = 'meteo_hangar'

    def __str__(self):
        return f"{self.nom_hangar or 'Hangar'}"
