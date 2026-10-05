from django.db import models
from localisation_app.modules.zones.models import syst_zones,syst_zones_old

class syst_collines(models.Model):
    COLLINE_ID=models.AutoField(primary_key=True,db_column='COLLINE_ID')
    COLLINE_NAME= models.CharField(max_length=100, null=False,db_column='COLLINE_NAME')
    ZONE_ID=models.ForeignKey(syst_zones,null=True,on_delete=models.CASCADE,db_column='ZONE_ID')
    LATITUDE= models.CharField(max_length=20, null=False,db_column='LATITUDE', default='-1')
    LONGITUDE= models.CharField(max_length=20, null=False,db_column='LONGITUDE', default='-1')
   

    class Meta:
        db_table = 'syst_collines'
    def __str__(self):
        return self.COLLINE_NAME
    
class syst_collines_old(models.Model):
    COLLINE_ID=models.AutoField(primary_key=True,db_column='COLLINE_ID')
    COLLINE_NAME= models.CharField(max_length=100, null=False,db_column='COLLINE_NAME')
    ZONE_ID=models.ForeignKey(syst_zones_old,null=True,on_delete=models.CASCADE,db_column='ZONE_ID')
    LATITUDE= models.CharField(max_length=20, null=False,db_column='LATITUDE', default='-1')
    LONGITUDE= models.CharField(max_length=20, null=False,db_column='LONGITUDE', default='-1')
   

    class Meta:
        db_table = 'syst_collines_old'
    def __str__(self):
        return self.COLLINE_NAME
    

