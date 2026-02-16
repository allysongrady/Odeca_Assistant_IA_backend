"""
Author: franssen <franssen@mediabox.bi>
description: Models for MeteoTypeActeur
Date: 2026-02-16
"""

from django.db import models
from django.utils import timezone


class MeteoTypeActeur(models.Model):
    type_acteur_id = models.AutoField(primary_key=True)
    label = models.CharField(max_length=100)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "meteo.meteo_type_acteur"
        managed = False
        ordering = ["-type_acteur_id"]

    def __str__(self):
        return self.label