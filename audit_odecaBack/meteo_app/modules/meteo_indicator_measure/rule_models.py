"""
    Author: Generated
    description: Modèle pour les résultats des règles météo
    Date: 2026-02-15
"""
from django.db import models
from django.utils import timezone


class MeteoRuleResult(models.Model):
    """Résultats de l'évaluation des règles météo sur les mesures"""
    
    id = models.AutoField(primary_key=True)
    
    # Référence à la règle
    rule_id = models.IntegerField(null=True, blank=True)
    
    # Référence à la mesure
    indicator_measure_id = models.IntegerField(null=True, blank=True)
    
    # Date de création
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        db_table = 'meteo"."meteo_rule_result'
        verbose_name = 'Résultat Règle Météo'
        verbose_name_plural = 'Résultats Règles Météo'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['rule_id']),
            models.Index(fields=['indicator_measure_id']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"Règle {self.rule_id} - Mesure {self.indicator_measure_id} - {self.created_at}"
