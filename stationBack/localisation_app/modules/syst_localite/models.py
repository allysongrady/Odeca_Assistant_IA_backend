from django.db import models
from localisation_app.modules.syst_district.models import syst_district

class syst_localite(models.Model):
    localite_id =models.AutoField(primary_key=True,db_column='localite_id')
    district = models.ForeignKey(syst_district,on_delete=models.CASCADE,null=True,db_column='district')
    lat = models.CharField(max_length=255,null=True,db_column='lat')
    lon = models.CharField(max_length=255,null=True,db_column='lon')
    polygone = models.CharField(max_length=255,null=True,db_column='polygone')
    localite = models.CharField(max_length=255,null=True,db_column='localite')
 
    class Meta:
        db_table = 'syst_localite'
    def __str__(self):
        return str(self.district)
     

