"""
    Author: franssen <franssen@mediabox.bi>
    description: Table des stations météo
    Date: 2026-02-13
"""
from django.db import models
from django.utils import timezone


class MeteoStation(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255, null=True, blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    altitude = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    installation_date = models.DateField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'meteo_station'
        verbose_name = 'Station Météo'
        verbose_name_plural = 'Stations Météo'
        indexes = [
            models.Index(fields=['is_active']),
            models.Index(fields=['location']),
        ]

    def __str__(self):
        return f"{self.id} - {self.name}"

    def save(self, *args, **kwargs):
        self.updated_at = timezone.now()
        super().save(*args, **kwargs)
