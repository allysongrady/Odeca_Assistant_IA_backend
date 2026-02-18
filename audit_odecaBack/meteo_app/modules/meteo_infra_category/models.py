"""
Author: franssen <franssen@mediabox.bi>
description: Models for meteo infrastructure (categorie, type, infrastructure)
Date: 2026-02-16
"""
from django.db import models
from django.utils import timezone


class MeteoInfraCategorie(models.Model):
    infra_categorie_id = models.AutoField(primary_key=True)
    description = models.TextField(null=True, blank=True)
    code = models.CharField(max_length=50, null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'meteo_infra_categorie'
        managed = False
        ordering = ['-infra_categorie_id']

    def __str__(self):
        return f"InfraCategorie({self.infra_categorie_id})"
