from django.db import models
class cafe_site_proprio(models.Model):
    PROPRIETAIRE_SITE_ID =models.AutoField(primary_key=True,db_column='PROPRIETAIRE_SITE_ID')
    PROPRIETAIRE_SITE_DESCR=models.CharField(max_length=100,null=False,db_column='PROPRIETAIRE_SITE_DESCR')

    class Meta:
        # managed=False
        db_table = 'cafe_site_proprio'
        
    def __str__(self):
        return self.PROPRIETAIRE_SITE_DESCR
    
class cafe_site_proprio2(models.Model):
    PROPRIETAIRE_SITE_ID =models.AutoField(primary_key=True,db_column='PROPRIETAIRE_SITE_ID')
    PROPRIETAIRE_SITE_DESCR=models.CharField(max_length=100,null=False,db_column='PROPRIETAIRE_SITE_DESCR')

    class Meta:
        # managed=False
        db_table = 'cafe_site_proprio2'
        
    def __str__(self):
        return self.PROPRIETAIRE_SITE_DESCR
    

