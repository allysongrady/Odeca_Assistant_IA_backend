from django.db import models
class syst_capteur_statut(models.Model):
    description=models.CharField(max_length=255,null=True,db_column='description')

    class Meta:
        # managed:False
        db_table = 'syst_capteur_statut'
    def __str__(self):
        return self.description 

