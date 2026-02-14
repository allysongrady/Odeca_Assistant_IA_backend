from django.db import models

from meteo_app.modules.ews_parameter.models import ews_parameter
from meteo_app.modules.ews_severity.models import ews_severity

from meteo_app.modules.syst_provinces.models import syst_provinces
from meteo_app.modules.meteo_weather_stationmeteo.models import meteo_weather_stationmeteo
class ews_rule(models.Model):
    rule_id = models.AutoField(primary_key=True, db_column="rule_id")

    parameter_id = models.ForeignKey(
        ews_parameter,
        on_delete=models.CASCADE,
        db_column="parameter_id",
        related_name="rules"
    )

    severity_id = models.ForeignKey(
        ews_severity,
        on_delete=models.CASCADE,
        db_column="severity_id",
        related_name="rules"
    )

    operator = models.CharField(max_length=2, default=">=")
    threshold_value = models.FloatField()

    aggregation = models.CharField(max_length=3, default="SUM")
    window_minutes = models.IntegerField(default=60)
    min_duration_minutes = models.IntegerField(default=5)

    province_id = models.ForeignKey(
        syst_provinces,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="province_id"
    )

    # station_id = models.ForeignKey(
    #     meteo_weather_stationmeteo,
    #     on_delete=models.SET_NULL,
    #     null=True,
    #     blank=True,
    #     db_column="station_id"
    # )
      # CORRECTION : Renommer le champ et utiliser related_name différent
    station = models.ForeignKey(
        meteo_weather_stationmeteo,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="station_id",  # Nom de la colonne dans la BDD
        related_name="rules"  # Nom de la relation inverse
    )

    enabled = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "ews_rule"

    def __str__(self):
        return f"Rule {self.rule_id}"
