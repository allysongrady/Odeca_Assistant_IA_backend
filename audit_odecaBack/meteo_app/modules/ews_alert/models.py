# meteo_app/modules/ews_alert/models.py
from django.db import models
from meteo_app.modules.meteo_rule.models import MeteoRule
from meteo_app.modules.ews_severity.models import ews_severity
from meteo_app.modules.ews_rule.models import ews_rule
from meteo_app.modules.meteo_weather_stationmeteo.models import MeteoWeatherStationMeteo


class ews_alert(models.Model):
    alert_id = models.AutoField(primary_key=True, db_column="alert_id")

    rule_id = models.ForeignKey(
        MeteoRule,
        on_delete=models.CASCADE,
        db_column="rule_id"
    )

    station_id = models.ForeignKey(
        MeteoWeatherStationMeteo,
        on_delete=models.CASCADE,
        db_column="station_id"
    )

    severity_id = models.ForeignKey(
        ews_severity,
        on_delete=models.CASCADE,
        db_column="severity_id"
    )

    measured_value = models.FloatField()
    threshold_value = models.FloatField()

    status = models.CharField(max_length=10, default="OPEN")
    triggered_at = models.DateTimeField(null=True)
    closed_at = models.DateTimeField(null=True)
    message = models.TextField(null=True)

    class Meta:
        db_table = "ews_alert"