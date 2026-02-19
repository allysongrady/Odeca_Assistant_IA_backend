"""
    Author: Generated
    description: Mesures collectées des indicateurs météo
    Date: 2026-02-15
"""
from django.db import models
from django.utils import timezone


class MeteoIndicatorMeasure(models.Model):
    id = models.AutoField(primary_key=True)
    
    # Relations
    indicator_id = models.IntegerField(null=True, blank=True)
    indicator_type_source_id = models.IntegerField(null=True, blank=True)
    meteo_status_action_id = models.IntegerField(null=True, blank=True, default=1)
    
    # Localisation
    quality = models.CharField(max_length=30, null=True, blank=True)
    province_id = models.IntegerField(null=True, blank=True)
    commune_id = models.IntegerField(null=True, blank=True)
    zone_id = models.IntegerField(null=True, blank=True)
    colline_id = models.IntegerField(null=True, blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    
    # Dates et temps
    measured_at = models.DateTimeField(null=True, blank=True)
    start = models.DateTimeField(null=True, blank=True)
    end = models.DateTimeField(null=True, blank=True, db_column='End')
    today = models.DateField(null=True, blank=True)
    observeddate = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    
    # Informations observateur
    deviceid = models.TextField(null=True, blank=True)
    observername = models.TextField(null=True, blank=True)
    observerorg = models.TextField(null=True, blank=True)
    
    # Données pluie 1h
    rain1hmode = models.TextField(null=True, blank=True)
    rain1hmm = models.FloatField(null=True, blank=True)
    rain1hintensity = models.TextField(null=True, blank=True)
    rain1hvaluemm = models.FloatField(null=True, blank=True)
    
    # Données pluie 3h
    rain3hmode = models.TextField(null=True, blank=True)
    rain3hmm = models.FloatField(null=True, blank=True)
    rain3hintensity = models.TextField(null=True, blank=True)
    rain3hvaluemm = models.FloatField(null=True, blank=True)
    
    # Données météo
    wind = models.TextField(null=True, blank=True)
    meteocomment = models.TextField(null=True, blank=True)
    
    # Données hydrologiques
    waterlevelclass = models.TextField(null=True, blank=True)
    watermarkcm = models.IntegerField(null=True, blank=True)
    riverrise30m = models.TextField(null=True, blank=True)
    waterreacheshouses = models.BooleanField(null=True, blank=True)
    roadcut = models.BooleanField(null=True, blank=True)
    hydrocomment = models.TextField(null=True, blank=True)
    
    # Données d'impact
    householdsaffected = models.IntegerField(null=True, blank=True)
    peopledisplaced = models.IntegerField(null=True, blank=True)
    injured = models.IntegerField(null=True, blank=True)
    deaths = models.IntegerField(null=True, blank=True)
    impactcomment = models.TextField(null=True, blank=True)
    
    # Médias
    photo1 = models.TextField(null=True, blank=True)
    photo2 = models.TextField(null=True, blank=True)
    audionote = models.TextField(null=True, blank=True)
    videoclip = models.TextField(null=True, blank=True)
    # photo1 = models.ImageField(upload_to="photos/", max_length=300, null=True, blank=True, db_column="photo1")
    # photo2 = models.ImageField(upload_to="photos/", max_length=300, null=True, blank=True, db_column="photo2")
    # audionote = models.FileField(upload_to="audionote/", max_length=300, null=True, blank=True, db_column="audionote")
    # videoclip = models.FileField(upload_to="videoclip/", max_length=300, null=True, blank=True, db_column="videoclip")

    # Validation
    localauthorityvalidated = models.BooleanField(null=True, blank=True)
    authorityname = models.TextField(null=True, blank=True)
    proposedindicatorlevel = models.TextField(null=True, blank=True)
    
    # Références supplémentaires
    priority_needs_id = models.IntegerField(null=True, blank=True)
    admin_id = models.BigIntegerField(null=True, blank=True)
    est_diffuse = models.IntegerField(default=0)
    meteo_rule_id = models.IntegerField(null=True, blank=True)
    pilier = models.SmallIntegerField(default=1)

    class Meta:
        db_table = 'meteo"."meteo_indicator_measure'
        managed = False
        verbose_name = 'Mesure Indicateur Météo'
        verbose_name_plural = 'Mesures Indicateurs Météo'
        indexes = [
            models.Index(fields=['commune_id'], name='idx_meteo_measure_commune'),
            models.Index(fields=['measured_at'], name='idx_meteo_measure_date'),
            models.Index(fields=['indicator_id'], name='idx_meteo_measure_indicator'),
            models.Index(fields=['province_id'], name='idx_meteo_measure_province'),
            models.Index(fields=['indicator_type_source_id'], name='idx_meteo_measure_source'),
            models.Index(fields=['meteo_status_action_id'], name='idx_meteo_measure_status'),
            models.Index(fields=['meteo_rule_id'], name='idx_meteo_measure_rule'),
        ]

    def __str__(self):
        return f"Mesure {self.id} - {self.measured_at}"

    
