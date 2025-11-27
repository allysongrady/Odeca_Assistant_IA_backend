from django.db import models

class admin_profil_user(models.Model):
    PROFIL_ID=models.BigAutoField(primary_key=True,db_column='PROFIL_ID') 
    PROFIL_DESCR=models.CharField(max_length=100,null=True,db_column='PROFIL_DESCR')
    IS_REGION=models.SmallIntegerField(null=True,db_column='IS_REGION',default=0)
    DESCRIPTION=models.TextField(null=True,db_column='DESCRIPTION')
    class Meta:
        # managed:False
        db_table = 'admin_profil_user'
    def __str__(self):
        return self.PROFIL_DESCR 

