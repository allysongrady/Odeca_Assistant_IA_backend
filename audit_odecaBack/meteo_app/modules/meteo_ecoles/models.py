# models_meteo_ecoles.py

from django.db import models

from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.collines.models import syst_collines

class MeteoEcoles(models.Model):
    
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
    province_id = models.ForeignKey(
        syst_provinces,
        null=True,
        blank=True,
        db_column='province_id',
        on_delete=models.CASCADE,
         related_name='syst_provinces'
    )
    commune_id = models.ForeignKey(
        syst_communes,
        null=True,
        blank=True,
        db_column='commune_id',
        on_delete=models.CASCADE,
        related_name='syst_communes'
    )
    zone_id = models.ForeignKey(
        syst_zones,
        null=True,
        blank=True,
        db_column='zone_id',
        on_delete=models.CASCADE,
        related_name='syst_zones'
    )
    colline_id = models.ForeignKey(
        syst_collines,
        null=True,
        blank=True,
        db_column='colline_id',
        on_delete=models.CASCADE,
        related_name='syst_collines'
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
