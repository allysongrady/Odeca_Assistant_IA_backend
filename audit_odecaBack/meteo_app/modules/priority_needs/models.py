"""
    Author: franssen <franssen@mediabox.bi>
    description: Table parent : meteo_priority_needs
    Date: 2026-02-13
"""

from django.db import models


class MeteoPriorityNeeds(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=200)
    created_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'meteo"."meteo_priority_needs'
        managed = False
        verbose_name = "Meteo Priority Need"
        verbose_name_plural = "Meteo Priority Needs"

    def __str__(self):
        return self.description