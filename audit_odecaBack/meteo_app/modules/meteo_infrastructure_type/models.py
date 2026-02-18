"""
Author: franssen <franssen@mediabox.bi>
description: Models for meteo infrastructure (type)
Date: 2026-02-16
"""
from django.db import models
from django.utils import timezone

from meteo_app.modules.meteo_infra_category.models import MeteoInfraCategorie


class MeteoInfrastructureType(models.Model):
    infrastructure_type_id = models.AutoField(primary_key=True)

    infra_categorie_id = models.ForeignKey(
        MeteoInfraCategorie,
        on_delete=models.CASCADE,
        db_column='infra_categorie_id',
        related_name='types'
    )

    label = models.CharField(max_length=100, null=False)
    code = models.CharField(max_length=50, null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    is_critical = models.SmallIntegerField(null=True, blank=True, default=0) 

    class Meta:
        db_table = 'meteo.meteo_infrastructure_type'
        managed = False
        ordering = ['-infrastructure_type_id']
        indexes = [
            models.Index(fields=['infra_categorie_id']),
            models.Index(fields=['label']),
        ]

    def __str__(self):
        return f"{self.label} ({self.infrastructure_type_id})"

