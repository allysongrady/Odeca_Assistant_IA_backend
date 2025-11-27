from django.db import models
from localisation_app.modules.syst_sous_prefecture.models import syst_sous_prefecture

class syst_district(models.Model):
    district_id =models.AutoField(primary_key=True,db_column='district_id')
    district=models.TextField(db_column='district',null=True)
    sous_prefecture = models.ForeignKey(syst_sous_prefecture,on_delete=models.CASCADE,null=True,db_column='sous_prefecture')
    lat = models.CharField(max_length=255,null=True,db_column='lat')
    lon = models.CharField(max_length=255,null=True,db_column='lon')
    polygone = models.CharField(max_length=255,null=True,db_column='polygone')
 
    class Meta:
        db_table = 'syst_district'
    def __str__(self):
        return self.district
     

