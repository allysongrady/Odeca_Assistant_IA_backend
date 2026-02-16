from django.db import models

from meteo_app.modules.type_source.models import MeteoIndicatorTypeSource
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.collines.models import syst_collines


class MeteoWeatherStationMeteo(models.Model):

    id = models.BigAutoField(
        primary_key=True,
        db_column='id'
    )

    station_id = models.CharField(
        max_length=50,
        unique=True,
        db_column='station_id'
    )

    description = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        db_column='description'
    )

    nom = models.CharField(
        max_length=50,
        db_column='nom'
    )

    persone_nom = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        db_column='persone_nom'
    )

    personne_prenom = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        db_column='personne_prenom'
    )

    personne_email = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        db_column='personne_email'
    )

    personne_tel = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        db_column='personne_tel'
    )

    latitude = models.FloatField(
        db_column='latitude'
    )

    longitude = models.FloatField(
        db_column='longitude'
    )

    timezone = models.CharField(
        max_length=50,
        db_column='timezone'
    )

    province_id = models.ForeignKey(
        syst_provinces,
        db_column='province_id',
        on_delete=models.CASCADE,
        related_name='meteo_weather_station_provinces'
    )
    indicator_type_source_id = models.ForeignKey(
        MeteoIndicatorTypeSource,
        db_column='indicator_type_source_id',
        on_delete=models.CASCADE,
        related_name='meteo_weather_station_indicator_type_sources'
    )

    commune_id = models.ForeignKey(
        syst_communes,
        db_column='commune_id',
        on_delete=models.CASCADE,
        related_name='meteo_weather_station_communes'
    )

    zone_id = models.ForeignKey(
        syst_zones,
        db_column='zone_id',
        on_delete=models.CASCADE,
        related_name='meteo_weather_station_zones'
    )

    colline_id = models.ForeignKey(
        syst_collines,
        db_column='colline_id',
        on_delete=models.CASCADE,
        related_name='meteo_weather_station_collines'
    )

    etat_station = models.SmallIntegerField(
        db_column='etat_station'
    )

    # ⚠️ Ajoutez UNIQUEMENT les champs suivants SI ils existent dans votre BDD
    # Sinon, commentez-les ou supprimez-les
    
    # altitude = models.FloatField(
    #     null=True,
    #     blank=True,
    #     db_column='altitude'
    # )

    # temperature = models.FloatField(
    #     null=True,
    #     blank=True,
    #     db_column='temperature'
    # )

    # humidite = models.FloatField(
    #     null=True,
    #     blank=True,
    #     db_column='humidite'
    # )

    # precipitation_24h = models.FloatField(
    #     null=True,
    #     blank=True,
    #     db_column='precipitation_24h'
    # )

    # vitesse_vent = models.FloatField(
    #     null=True,
    #     blank=True,
    #     db_column='vitesse_vent'
    # )

    # direction_vent = models.CharField(
    #     max_length=10,
    #     null=True,
    #     blank=True,
    #     db_column='direction_vent'
    # )

    # pression = models.FloatField(
    #     null=True,
    #     blank=True,
    #     db_column='pression'
    # )

    # statut = models.CharField(
    #     max_length=50,
    #     null=True,
    #     blank=True,
    #     db_column='statut'
    # )

    # derniere_mesure = models.DateTimeField(
    #     null=True,
    #     blank=True,
    #     db_column='derniere_mesure'
    # )

    class Meta:
        db_table = 'meteo_weather_stationmeteo'
        managed = False  # ← Important : Django ne touche pas à cette table
        verbose_name = "Station Météo"

    def __str__(self):
        return f"{self.nom} - {self.description}"