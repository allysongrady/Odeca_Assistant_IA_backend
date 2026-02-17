"""
    Author: Franssen <franssen@mediabox.bi>
    Date: 2026-02-15
    Description: Model for meteo_indicator table
"""

from django.db import models


class MeteoIndicator(models.Model):
    id = models.AutoField(primary_key=True)
    code = models.CharField(max_length=50, unique=True)
    label = models.CharField(max_length=100)
    unit = models.CharField(max_length=20, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=False, auto_now=False, null=True, blank=True)
    numerotation = models.SmallIntegerField(null=True, blank=True)

    class Meta:
        db_table = 'meteo"."meteo_indicator'
        managed = False
        verbose_name = "Meteo Indicator"
        verbose_name_plural = "Meteo Indicators"
        ordering = ['numerotation', 'id']

    def __str__(self):
        return f"{self.code} - {self.label}"
