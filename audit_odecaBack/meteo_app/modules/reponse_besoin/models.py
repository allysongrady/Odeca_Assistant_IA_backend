"""
Author: Generated
description: Model for reponse_besoin table
Date: 2026-02-17
"""

from django.db import models
from django.utils import timezone


class ReponseBesoin(models.Model):
    id = models.AutoField(primary_key=True)
    id_remonte = models.IntegerField()  # FK vers remonte_pilier
    id_besoin = models.IntegerField()  # FK vers meteo_priority_needs
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'meteo"."reponse_besoin'
        managed = False
        verbose_name = "Réponse Besoin"
        verbose_name_plural = "Réponses Besoins"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Réponse #{self.id} - Remontée {self.id_remonte}"
