from django.db import models
from localisation_app.modules.syst_region.models import syst_region

class syst_prefecture(models.Model):
    prefecture_id =models.AutoField(primary_key=True,db_column='prefecture_id')
    region = models.ForeignKey(syst_region,on_delete=models.CASCADE,null=True,db_column='region')
    lat = models.CharField(max_length=255,null=True,db_column='lat')
    lon = models.CharField(max_length=255,null=True,db_column='lon')
    prefecture = models.CharField(max_length=255,null=True,db_column='prefecture')
    polygone = models.CharField(max_length=255,null=True,db_column='polygone')
 
    class Meta:
        db_table = 'syst_prefecture'
    def __str__(self):
        return str(self.prefecture_id)
     

