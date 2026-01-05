from django.db import models

class syst_type_acteur(models.Model):
    TYPE_ACTEUR_ID=models.BigAutoField(primary_key=True,db_column="TYPE_ACTEUR_ID")
    TYPE_ACTEUR_DESCR=models.CharField(max_length=50,null=True) 
    class Meta:
        db_table = 'syst_type_acteur'
    def __str__(self):
        return self.TYPE_ACTEUR_DESCR 

