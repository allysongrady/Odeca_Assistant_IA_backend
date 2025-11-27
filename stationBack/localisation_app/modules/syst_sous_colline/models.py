from django.db import models
from localisation_app.modules.collines.models import syst_collines
class syst_sous_colline(models.Model):
    SOUS_COLLINE_ID =models.AutoField(primary_key=True,db_column='SOUS_COLLINE_ID')
    SOUS_COLLINE = models.CharField(max_length=255, null=False,db_column='SOUS_COLLINE')
    COLLINE_ID=models.ForeignKey(syst_collines,null=True,on_delete=models.CASCADE,db_column='COLLINE_ID')
    LATITUDE= models.CharField(max_length=255, null=False,db_column='LATITUDE')
    LONGITUDE= models.CharField(max_length=255, null=False,db_column='LONGITUDE')

    class Meta:
        db_table = 'syst_sous_colline'
    def __str__(self):
        return self.SOUS_COLLINE
    

