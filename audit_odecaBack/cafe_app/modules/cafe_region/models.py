from django.db import models
class cafe_region(models.Model):
    REGION_ID=models.AutoField(primary_key=True,db_column='REGION_ID')
    REGION_DESCR=models.CharField(max_length=255,null=False,db_column='REGION_DESCR')
    LATITUDE=models.IntegerField(null=True,db_column='LATITUDE', default=-1)
    LONGITUDE=models.IntegerField(null=True,db_column='LONGITUDE', default=-1)
    COULEUR=models.CharField(max_length=255,null=True,db_column='COULEUR')

    class Meta:
        # managed=False
        db_table = 'cafe_region'
        
    def __str__(self):
        return str(self.REGION_DESCR)
    

    

