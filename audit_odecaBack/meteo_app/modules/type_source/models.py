"""
    Author: Franssen <franssen@mediabox.bi>
    Date: 2026-02-15
    Description: Model for meteo_indicator_type_source table
"""

from django.db import models


class MeteoIndicatorTypeSource(models.Model):
    id = models.AutoField(primary_key=True)
    label = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=False, auto_now=False, null=True, blank=True)

    class Meta:
        db_table = 'meteo"."meteo_indicator_type_source'
        managed = False
        verbose_name = "Meteo Indicator Type Source"
        verbose_name_plural = "Meteo Indicator Type Sources"

    def __str__(self):
        return self.label