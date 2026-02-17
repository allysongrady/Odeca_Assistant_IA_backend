from django.db import models

from meteo_app.modules.meteo_weather_stationmeteo.models import MeteoWeatherStationMeteo


class MeteoWeatherStationObservation(models.Model):

    id = models.BigAutoField(
        primary_key=True,
        db_column='id'
    )
    code = models.CharField(
        max_length=80,
        unique=True,
        db_index=True,
        editable=False,
        db_column='code',
        null=True,
        blank=True,
    )

    obs_time_utc = models.DateTimeField(
        db_column='obs_time_utc'
    )

    obs_time_local = models.DateTimeField(
        db_column='obs_time_local'
    )

    epoch = models.BigIntegerField(
        db_column='epoch'
    )

    solar_radiation_high = models.FloatField(
        null=True,
        blank=True,
        db_column='solar_radiation_high'
    )

    uv_high = models.IntegerField(
        null=True,
        blank=True,
        db_column='uv_high'
    )

    winddir_avg = models.IntegerField(
        null=True,
        blank=True,
        db_column='winddir_avg'
    )

    humidity_high = models.IntegerField(
        null=True,
        blank=True,
        db_column='humidity_high'
    )

    humidity_low = models.IntegerField(
        null=True,
        blank=True,
        db_column='humidity_low'
    )

    humidity_avg = models.IntegerField(
        null=True,
        blank=True,
        db_column='humidity_avg'
    )

    temp_high = models.FloatField(
        null=True,
        blank=True,
        db_column='temp_high'
    )

    temp_low = models.FloatField(
        null=True,
        blank=True,
        db_column='temp_low'
    )

    temp_avg = models.FloatField(
        null=True,
        blank=True,
        db_column='temp_avg'
    )

    windspeed_high = models.FloatField(
        null=True,
        blank=True,
        db_column='windspeed_high'
    )

    windspeed_low = models.FloatField(
        null=True,
        blank=True,
        db_column='windspeed_low'
    )

    windspeed_avg = models.FloatField(
        null=True,
        blank=True,
        db_column='windspeed_avg'
    )

    windgust_high = models.FloatField(
        null=True,
        blank=True,
        db_column='windgust_high'
    )

    windgust_low = models.FloatField(
        null=True,
        blank=True,
        db_column='windgust_low'
    )

    windgust_avg = models.FloatField(
        null=True,
        blank=True,
        db_column='windgust_avg'
    )

    dewpt_high = models.FloatField(
        null=True,
        blank=True,
        db_column='dewpt_high'
    )

    dewpt_low = models.FloatField(
        null=True,
        blank=True,
        db_column='dewpt_low'
    )

    dewpt_avg = models.FloatField(
        null=True,
        blank=True,
        db_column='dewpt_avg'
    )

    windchill_high = models.FloatField(
        null=True,
        blank=True,
        db_column='windchill_high'
    )

    windchill_low = models.FloatField(
        null=True,
        blank=True,
        db_column='windchill_low'
    )

    windchill_avg = models.FloatField(
        null=True,
        blank=True,
        db_column='windchill_avg'
    )

    heatindex_high = models.FloatField(
        null=True,
        blank=True,
        db_column='heatindex_high'
    )

    heatindex_low = models.FloatField(
        null=True,
        blank=True,
        db_column='heatindex_low'
    )

    heatindex_avg = models.FloatField(
        null=True,
        blank=True,
        db_column='heatindex_avg'
    )

    pressure_max = models.FloatField(
        null=True,
        blank=True,
        db_column='pressure_max'
    )

    pressure_min = models.FloatField(
        null=True,
        blank=True,
        db_column='pressure_min'
    )

    pressure_trend = models.FloatField(
        null=True,
        blank=True,
        db_column='pressure_trend'
    )

    precip_rate = models.FloatField(
        null=True,
        blank=True,
        db_column='precip_rate'
    )

    precip_total = models.FloatField(
        null=True,
        blank=True,
        db_column='precip_total'
    )

    qc_status = models.IntegerField(
        db_column='qc_status'
    )

    created_at = models.DateTimeField(
        null=True,
        blank=True,
        db_column='created_at'
    )

    updated_at = models.DateTimeField(
        null=True,
        blank=True,
        db_column='updated_at'
    )

    station = models.ForeignKey(
        MeteoWeatherStationMeteo,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='observations',
        db_column='station_id',
        to_field='station_id',
    )

    alert_processed = models.BooleanField(
        default=False,
        db_column='alert_processed'
    )

    class Meta:
        db_table = 'meteo_weather_observationmeteo'
        verbose_name = "Observation Météo"

    def __str__(self):
        return f"Observation {self.station_id} - {self.obs_time_utc}"