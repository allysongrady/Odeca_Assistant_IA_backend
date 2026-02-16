"""
Author: Franssen <franssen@mediabox.bi>
description: Model for meteo_rule
Date: 2026-02-15
"""
from django.db import models
from django.utils import timezone
from meteo_app.modules.indicateur.models import MeteoIndicator


class MeteoRule(models.Model):
    id = models.AutoField(primary_key=True)

    indicator = models.ForeignKey(
        MeteoIndicator,
        on_delete=models.SET_NULL,
        null=True,
        db_column='indicator_id',
        related_name='rules'
    )

    vigilance_threshold = models.DecimalField(max_digits=20, decimal_places=6, null=True, blank=True)
    alert_threshold = models.DecimalField(max_digits=20, decimal_places=6, null=True, blank=True)
    weight = models.DecimalField(max_digits=20, decimal_places=6, default=1)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)
    description = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'meteo"."meteo_rule'
        managed = False
        ordering = ['-id']
        verbose_name = "Meteo Rule"
        verbose_name_plural = "Meteo Rules"
        indexes = [
            models.Index(fields=['indicator']),
            models.Index(fields=['active']),
        ]

    def __str__(self):
        code = getattr(self.indicator, 'code', None)
        desc = self.description or ''
        return f"Rule({self.id}) - {code or 'indicator'} - {desc}"
