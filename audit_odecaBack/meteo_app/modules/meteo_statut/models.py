"""
    Author: franssen <franssen@mediabox.bi>
    description: Table parent : Statuts des stations météo
    Date: 2026-02-13
"""
from django.db import models

class MeteoStatut(models.Model):
    id = models.SmallAutoField(primary_key=True)
    label = models.CharField(max_length=100)

    class Meta:
        db_table = 'meteo_statut'
        verbose_name = 'Statut Météo'
        verbose_name_plural = 'Statuts Météo'

    def __str__(self):
        return self.label
