"""
    Author: franssen <franssen@mediabox.bi>
    description: Table enfant : Qualité quotidienne des données météo par station
    Date: 2026-02-13
"""
from django.db import models
from django.utils import timezone
from meteo_app.modules.meteo_station.models import MeteoStation
from meteo_app.modules.meteo_statut.models import MeteoStatut

class MeteoQualityDaily(models.Model):
    id = models.BigAutoField(primary_key=True)
    station = models.ForeignKey(
        MeteoStation,
        on_delete=models.CASCADE,
        db_column='station_id',
        related_name='quality_records'
    )
    statut = models.ForeignKey(
        MeteoStatut,
        on_delete=models.CASCADE,
        db_column='statut_id',
        related_name='quality_records_statut'
    )
    day_date = models.DateField()
    expected_slots = models.IntegerField(default=288)
    received_slots = models.IntegerField(default=0)
    completeness_packets = models.FloatField(default=0.0)
    completeness_fields = models.FloatField(null=True, blank=True)
    on_time_slots = models.IntegerField(default=0)
    delayed_slots = models.IntegerField(default=0)
    critical_slots = models.IntegerField(default=0)
    avg_delay_minutes = models.FloatField(null=True, blank=True)
    valid_measures = models.IntegerField(default=0)
    invalid_measures = models.IntegerField(default=0)
    precision_level = models.CharField(max_length=10, null=True, blank=True)
    quality_score = models.FloatField(default=0.0)
    global_status = models.CharField(max_length=10)
    notes = models.TextField(null=True, blank=True)
    computed_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'meteo_quality_daily'
        verbose_name = 'Qualité Quotidienne Météo'
        verbose_name_plural = 'Qualités Quotidiennes Météo'
        constraints = [
            models.UniqueConstraint(
                fields=['station', 'day_date'],
                name='uq_station_date'
            )
        ]
        indexes = [
            models.Index(fields=['station', 'day_date']),
            models.Index(fields=['day_date']),
        ]

    def __str__(self):
        return f"{self.station.id} - {self.day_date}"

    @property
    def completeness_percentage(self):
        """Retourne le pourcentage de complétude"""
        if self.expected_slots > 0:
            return (self.received_slots / self.expected_slots) * 100
        return 0.0

    @property
    def is_complete(self):
        """Vérifie si les données sont complètes"""
        return self.received_slots >= self.expected_slots