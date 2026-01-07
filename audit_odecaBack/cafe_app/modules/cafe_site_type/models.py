from django.db import models
class cafe_site_type(models.Model):
    TYPE_SITE_ID =models.AutoField(primary_key=True,db_column='TYPE_SITE_ID')
    TYPE_SITE_DESCR=models.CharField(max_length=100,null=False,db_column='TYPE_SITE_DESCR')
    COULEUR=models.CharField(max_length=100,null=True,db_column='COULEUR')

    class Meta:
        # managed=False
        db_table = 'cafe_site_type'
        
    def __str__(self):
        return str(self.TYPE_SITE_DESCR)
    

