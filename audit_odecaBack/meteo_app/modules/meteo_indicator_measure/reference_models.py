"""
    Author: Generated
    description: Modèles pour les tables de référence (localisation)
    Date: 2026-02-15
"""
from django.db import models


class SystProvince(models.Model):
    """Provinces du système"""
    
    province_id = models.AutoField(primary_key=True, db_column='PROVINCE_ID')
    province_name = models.CharField(max_length=100, db_column='PROVINCE_NAME')
    province_latitude = models.CharField(max_length=50, default='-1', db_column='PROVINCE_LATITUDE')
    province_longitude = models.CharField(max_length=50, default='-1', db_column='PROVINCE_LONGITUDE')
    objectif = models.CharField(max_length=20, null=True, blank=True, db_column='OBJECTIF')
    
    class Meta:
        db_table = 'syst_provinces'
        managed = False
        verbose_name = 'Province'
        verbose_name_plural = 'Provinces'
    
    def __str__(self):
        return self.province_name


class SystCommune(models.Model):
    """Communes du système"""
    
    commune_id = models.SmallAutoField(primary_key=True, db_column='COMMUNE_ID')
    commune_name = models.CharField(max_length=100, db_column='COMMUNE_NAME')
    province_id = models.SmallIntegerField(db_column='PROVINCE_ID')
    commune_latitude = models.FloatField(default=-1, db_column='COMMUNE_LATITUDE')
    commune_longitude = models.FloatField(default=-1, db_column='COMMUNE_LONGITUDE')
    polygon = models.TextField(null=True, blank=True, db_column='POLYGON')
    
    class Meta:
        db_table = 'syst_communes'
        managed = False
        verbose_name = 'Commune'
        verbose_name_plural = 'Communes'
    
    def __str__(self):
        return self.commune_name


class SystZone(models.Model):
    """Zones du système"""
    
    zone_id = models.SmallAutoField(primary_key=True, db_column='ZONE_ID')
    zone_name = models.CharField(max_length=100, db_column='ZONE_NAME')
    commune_id = models.SmallIntegerField(null=True, blank=True, db_column='COMMUNE_ID')
    latitude = models.FloatField(default=-1, db_column='LATITUDE')
    longitude = models.FloatField(default=-1, db_column='LONGITUDE')
    
    class Meta:
        db_table = 'syst_zones'
        managed = False
        verbose_name = 'Zone'
        verbose_name_plural = 'Zones'
    
    def __str__(self):
        return self.zone_name


class SystColline(models.Model):
    """Collines du système"""
    
    colline_id = models.SmallAutoField(primary_key=True, db_column='COLLINE_ID')
    colline_name = models.CharField(max_length=100, db_column='COLLINE_NAME')
    zone_id = models.SmallIntegerField(null=True, blank=True, db_column='ZONE_ID')
    latitude = models.FloatField(default=-1, db_column='LATITUDE')
    longitude = models.FloatField(default=-1, db_column='LONGITUDE')
    
    class Meta:
        db_table = 'syst_collines'
        managed = False
        verbose_name = 'Colline'
        verbose_name_plural = 'Collines'
    
    def __str__(self):
        return self.colline_name
