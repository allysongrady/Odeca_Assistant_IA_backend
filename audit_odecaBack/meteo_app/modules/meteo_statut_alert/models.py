"""
    Author: Kiro AI
    description: Table : Statut des alertes météo
    Date: 2026-02-18
"""
from django.db import models

class MeteoStatutAlert(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'statut_alert'
        managed = False
        verbose_name = 'Statut Alert'
        verbose_name_plural = 'Statuts Alert'

    def __str__(self):
        return self.description or f"Statut {self.id}"
