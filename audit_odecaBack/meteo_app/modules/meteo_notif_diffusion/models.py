"""
Author: Franssen <franssen@mediabox.bi>
Description: Model for meteo_notif_diffusion
Date: 2026-02-18
"""

from django.db import models
from django.utils import timezone


class MeteoNotifDiffusion(models.Model):
    id_meteo_notif = models.BigAutoField(primary_key=True, db_column="id_meteo_notif")
    nom = models.CharField(max_length=150, null=True, blank=True)
    telephone = models.CharField(max_length=20)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'meteo"."meteo_notif_diffusion'
        managed = False
        ordering = ["-id_meteo_notif"]

    def __str__(self):
        return f"{self.nom or ''} - {self.telephone}"
