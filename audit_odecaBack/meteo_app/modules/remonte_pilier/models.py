"""
Author: Generated
description: Model for remonte_pilier table
Date: 2026-02-17
"""

from django.db import models
from django.utils import timezone


class RemontePilier(models.Model):
    id = models.AutoField(primary_key=True)
    id_type = models.IntegerField()  # FK vers meteo_report_type
    code_alerte = models.IntegerField()  # FK vers meteo_alert
    nombre = models.IntegerField(default=0)
    id_acteur = models.IntegerField()  # FK vers meteo_acteur
    path = models.TextField(null=True, blank=True)
    commentaire = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'meteo"."remonte_pilier'
        managed = False
        verbose_name = "Remontée Pilier"
        verbose_name_plural = "Remontées Pilier"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Remontée #{self.id} - Alerte {self.code_alerte}"
