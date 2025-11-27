from django.db import models
from localisation_app.modules.syst_prefecture.models import syst_prefecture

class syst_sous_prefecture(models.Model):
    sous_prefecture_id =models.AutoField(primary_key=True,db_column='sous_prefecture_id')
    prefecture = models.ForeignKey(syst_prefecture,on_delete=models.CASCADE,null=True,db_column='prefecture')
    sous_prefecture=models.TextField(db_column='sous_prefecture')
    lat = models.CharField(max_length=255,null=True,db_column='lat')
    lon = models.CharField(max_length=255,null=True,db_column='lon')
    polygone = models.CharField(max_length=255,null=True,db_column='polygone')
 
    class Meta:
        db_table = 'syst_sous_prefecture'
    def __str__(self):
        return self.sous_prefecture
     

