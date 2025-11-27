from django.db import models


class syst_region(models.Model):
    region_id =models.AutoField(primary_key=True,db_column='region_id')
    region = models.TextField(null=True,db_column='region')
    lat = models.CharField(max_length=255,null=True,db_column='lat')
    lon = models.CharField(max_length=255,null=True,db_column='lon')
    polygone = models.CharField(max_length=255,null=True,db_column='polygone')
    couleur = models.CharField(max_length=255,null=True,db_column='couleur')
    class Meta:
        db_table = 'syst_region'
    def __str__(self):
        return str(self.region_id)
    

     

