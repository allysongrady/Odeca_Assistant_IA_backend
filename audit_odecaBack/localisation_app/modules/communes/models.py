from django.db import models
from localisation_app.modules.provinces.models import syst_provinces,syst_provinces_old


class syst_communes(models.Model):
    COMMUNE_ID = models.AutoField(primary_key=True, db_column='COMMUNE_ID')
    COMMUNE_NAME = models.CharField(max_length=100, null=False, db_column='COMMUNE_NAME')
    PROVINCE_ID = models.ForeignKey(syst_provinces, null=True, on_delete=models.CASCADE, db_column='PROVINCE_ID')
    COMMUNE_LATITUDE = models.FloatField(null=False, db_column='COMMUNE_LATITUDE', default=-1.0)
    COMMUNE_LONGITUDE = models.FloatField(null=False, db_column='COMMUNE_LONGITUDE', default=-1.0)
    POLYGON = models.TextField(null=True, db_column='POLYGON')

    class Meta:
        db_table = 'syst_communes'

    def __str__(self):
        return self.COMMUNE_NAME


class syst_communes_old(models.Model):
    COMMUNE_ID = models.AutoField(primary_key=True, db_column='COMMUNE_ID')
    COMMUNE_NAME = models.CharField(max_length=100, null=False, db_column='COMMUNE_NAME')
    PROVINCE_ID = models.ForeignKey(syst_provinces_old, null=True, on_delete=models.CASCADE, db_column='PROVINCE_ID')
    COMMUNE_LATITUDE = models.FloatField(null=False, db_column='COMMUNE_LATITUDE', default=-1.0)
    COMMUNE_LONGITUDE = models.FloatField(null=False, db_column='COMMUNE_LONGITUDE', default=-1.0)
    POLYGON = models.TextField(null=True, db_column='POLYGON')

    class Meta:
        db_table = 'syst_communes_old'

    def __str__(self):
        return self.COMMUNE_NAME
