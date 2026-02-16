"""
Author: Franssen <franssen@mediabox.bi>
description: Model for meteo_alert_history
Date: 2026-02-16
"""
from django.db import models
from django.utils import timezone

from gestionUtilisateur.modules.admin_user.models import admin_user_new
from meteo_app.modules.alert.models import MeteoAlert
from meteo_app.modules.type_source.models import MeteoIndicatorTypeSource
from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure
from meteo_app.modules.status_action.models import MeteoStatusAction
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.collines.models import syst_collines


class MeteoAlertHistory(models.Model):
    id = models.AutoField(primary_key=True)

    indicator_measure_id = models.ForeignKey(
        MeteoIndicatorMeasure,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="indicator_measure_id",
        related_name="alert_histories",
    )

    province_id = models.ForeignKey(
        syst_provinces,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="province_id",
        related_name="meteo_alert_histories",
    )

    commune_id = models.ForeignKey(
        syst_communes,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="commune_id",
        related_name="meteo_alert_histories",
    )

    zone_id = models.ForeignKey(
        syst_zones,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="zone_id",
        related_name="meteo_alert_histories",
    )

    colline_id = models.ForeignKey(
        syst_collines,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="colline_id",
        related_name="meteo_alert_histories",
    )

    admin_id = models.ForeignKey(
        admin_user_new,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="admin_id",
        related_name="meteo_alert_histories",
    )

    alert_id = models.ForeignKey(
        MeteoAlert,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="alert_id",
        related_name="histories",
    )

    level = models.CharField(max_length=20)

    meteo_status_action_id = models.ForeignKey(
        MeteoStatusAction,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="meteo_status_action_id",
        related_name="alert_histories",
        default=1,
    )

    indicator_type_source_id = models.ForeignKey(
        MeteoIndicatorTypeSource,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column="indicator_type_source_id",
        related_name="alert_histories",
    )

    comment = models.TextField(null=True, blank=True)

    effective_from = models.DateTimeField(default=timezone.now)
    effective_to = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "meteo.meteo_alert_history"
        managed = False
        ordering = ["-id"]
        indexes = [
            models.Index(fields=["level"], name="idx_hist_level_dj"),
            models.Index(fields=["indicator_measure_id"], name="idx_hist_measure_dj"),
            models.Index(fields=["province_id"], name="idx_hist_province_dj"),
            models.Index(fields=["meteo_status_action_id"], name="idx_hist_status_dj"),
        ]

    def __str__(self):
        return f"AlertHistory({self.id}) level={self.level}"