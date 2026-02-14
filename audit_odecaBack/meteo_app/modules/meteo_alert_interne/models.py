# models_meteo_alert_interne.py

from django.db import models
from meteo_app.modules.meteo_weather_stationmeteo.models import meteo_weather_stationmeteo
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.collines.models import syst_collines

class MeteoAlertInterne(models.Model):
    
    alert_interne_id = models.AutoField(
        primary_key=True,
        db_column='alert_interne_id'
    )

    severity = models.SmallIntegerField(
        null=False,
        blank=False,
        db_column='severity'
    )

    colline_id = models.ForeignKey(
        syst_collines,
        null=True,
        blank=True,
        db_column='colline_id',
        on_delete=models.CASCADE,
        related_name='alerts_colline'
    )

    indicateur = models.TextField(
        null=False,
        blank=False,
        db_column='indicateur'
    )

    station_id = models.ForeignKey(
      meteo_weather_stationmeteo,
      null=True,
      blank=True,
      db_column='station_id',
      on_delete=models.CASCADE,
      related_name='alerts_station'
  )

    date_save = models.DateTimeField(
        auto_now_add=True,
        db_column='date_save'
    )

    statut_alert_interne = models.IntegerField(
        default=1,
        db_column='statut_alert_interne'
    )

    id_config = models.IntegerField(
        null=True,
        blank=True,
        db_column='id_config'
    )

    province_id = models.ForeignKey(
        syst_provinces,
        null=True,
        blank=True,
        db_column='province_id',
        on_delete=models.CASCADE,
        related_name='alerts_province'
    )

    commune_id = models.ForeignKey(
        syst_communes,
        null=True,
        blank=True,
        db_column='commune_id',
        on_delete=models.CASCADE,
        related_name='alerts_commune'
    )

    zone_id = models.ForeignKey(
        syst_zones,
        null=True,
        blank=True,
        db_column='zone_id',
        on_delete=models.CASCADE,
        related_name='alerts_zone'
    )

    class Meta:
        db_table = 'meteo_alert_interne'

    def __str__(self):
        return f"Alert {self.indicateur}"