"""
    Author: Franssen <franssen@mediabox.bi>
    Date: 2026-02-15
    Description: Model for meteo_status_action table
"""


from django.db import models


class MeteoStatusAction(models.Model):
    id = models.AutoField(primary_key=True)
    label = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=False, auto_now=False, null=True, blank=True)

    class Meta:
        db_table = 'meteo"."meteo_status_action'
        managed = False
        verbose_name = "Meteo Status Action"
        verbose_name_plural = "Meteo Status Actions"

    def __str__(self):
        return self.label