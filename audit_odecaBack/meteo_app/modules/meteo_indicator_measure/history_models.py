from django.db import models
from django.utils import timezone

from meteo_app.modules.status_action.models import MeteoStatusAction
from meteo_app.modules.type_source.models import MeteoIndicatorTypeSource
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from meteo_app.modules.alert.models import MeteoAlert

from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.collines.models import syst_collines
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.provinces.models import syst_provinces

from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure


class MeteoAlertHistory(models.Model):
    id = models.AutoField(primary_key=True)

    indicator_measure = models.ForeignKey(
        MeteoIndicatorMeasure,
        on_delete=models.CASCADE,
        db_column='indicator_measure_id',
        related_name='alert_histories'
    )

    province = models.ForeignKey(
        syst_provinces,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='province_id'
    )
    commune = models.ForeignKey(
        syst_communes,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='commune_id'
    )
    zone = models.ForeignKey(
        syst_zones,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='zone_id'
    )
    colline = models.ForeignKey(
        syst_collines,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='colline_id'
    )

    admin = models.ForeignKey(
        admin_user_new,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='admin_id'
    )
    alert = models.ForeignKey(
        MeteoAlert,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='alert_id'
    )

    level = models.CharField(max_length=20)

    meteo_status_action = models.ForeignKey(
        MeteoStatusAction,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='meteo_status_action_id'
    )

    indicator_type_source = models.ForeignKey(
        MeteoIndicatorTypeSource,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='indicator_type_source_id'
    )

    comment = models.TextField(null=True, blank=True)

    effective_from = models.DateTimeField(default=timezone.now)
    effective_to = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'meteo"."meteo_alert_history'
        managed = False
        ordering = ['-created_at']

    def __str__(self):
        return f"Alerte {self.level} - Mesure {self.indicator_measure_id} - {self.created_at}"