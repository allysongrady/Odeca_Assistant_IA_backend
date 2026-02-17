"""
Author: franssen <franssen@mediabox.bi>
description: Référentiels - types de rapport & besoins prioritaires
Date: 2026-02-17
"""
from django.db import models
from django.utils import timezone


class MeteoReportType(models.Model):
    report_type_id = models.AutoField(primary_key=True)
    code = models.CharField(max_length=30, unique=True)
    label = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'meteo"."meteo_report_type'
        managed = False
        ordering = ["-report_type_id"]

    def __str__(self):
        return f"{self.code} - {self.label}"
