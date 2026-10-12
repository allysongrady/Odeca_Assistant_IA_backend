from django.db import models
from localisation_app.modules.communes.models import syst_communes,syst_communes_old
# class syst_zones(models.Model):
#     ZONE_ID =models.AutoField(primary_key=True,db_column='ZONE_ID')
#     ZONE_NAME = models.CharField(max_length=50, null=False,db_column='ZONE_NAME')
#     COMMUNE_ID=models.ForeignKey(syst_communes,null=True,on_delete=models.CASCADE,db_column='COMMUNE_ID')
#     LATITUDE = models.CharField(max_length=20, null=False,db_column='LATITUDE', default='-1')
#     LONGITUDE = models.CharField(max_length=20, null=False,db_column='LONGITUDE', default='-1')


#     class Meta:
#         db_table = 'syst_zones'
#     def __str__(self):
#         return self.ZONE_NAME
class syst_zones(models.Model):
    ZONE_ID =models.AutoField(primary_key=True,db_column='ZONE_ID')
    ZONE_NAME = models.CharField(max_length=50, null=False,db_column='ZONE_NAME')
    COMMUNE_ID=models.ForeignKey(syst_communes,null=True,on_delete=models.CASCADE,db_column='COMMUNE_ID')
    LATITUDE = models.CharField(max_length=20, null=False,db_column='LATITUDE', default='-1')
    LONGITUDE = models.CharField(max_length=20, null=False,db_column='LONGITUDE', default='-1')


    class Meta:
        db_table = 'syst_zones'
    def __str__(self):
        return self.ZONE_NAME

class syst_zones_old(models.Model):
    ZONE_ID =models.AutoField(primary_key=True,db_column='ZONE_ID')
    ZONE_NAME = models.CharField(max_length=50, null=False,db_column='ZONE_NAME')
    COMMUNE_ID=models.ForeignKey(syst_communes_old,null=True,on_delete=models.CASCADE,db_column='COMMUNE_ID')
    LATITUDE = models.CharField(max_length=20, null=False,db_column='LATITUDE', default='-1')
    LONGITUDE = models.CharField(max_length=20, null=False,db_column='LONGITUDE', default='-1')


    class Meta:
        db_table = 'syst_zones_old'
    def __str__(self):
        return self.ZONE_NAME


