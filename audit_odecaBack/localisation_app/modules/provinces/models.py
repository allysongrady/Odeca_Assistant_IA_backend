from django.db import models

class syst_provinces(models.Model):
    PROVINCE_ID =models.AutoField(primary_key=True,db_column='PROVINCE_ID')
    PROVINCE_NAME = models.CharField(max_length=100, null=False,db_column='PROVINCE_NAME')
    OBJECTIF = models.CharField(max_length=20,null=False,db_column='OBJECTIF')
    PROVINCE_LATITUDE = models.FloatField(null=False,db_column='PROVINCE_LATITUDE')
    PROVINCE_LONGITUDE = models.CharField(max_length=20, null=False,db_column='PROVINCE_LONGITUDE')
    class Meta:
        db_table = 'syst_provinces'
    def __str__(self):
        return self.PROVINCE_NAME
    
class syst_provinces_old(models.Model):
    PROVINCE_ID =models.AutoField(primary_key=True,db_column='PROVINCE_ID')
    PROVINCE_NAME = models.CharField(max_length=100, null=False,db_column='PROVINCE_NAME')
    OBJECTIF = models.CharField(max_length=20,null=False,db_column='OBJECTIF')
    PROVINCE_LATITUDE = models.FloatField(null=False,db_column='PROVINCE_LATITUDE')
    PROVINCE_LONGITUDE = models.CharField(max_length=20, null=False,db_column='PROVINCE_LONGITUDE')
    class Meta:
        db_table = 'syst_provinces_old'
    def __str__(self):
        return self.PROVINCE_NAME