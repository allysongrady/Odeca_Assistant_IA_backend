from django.db import models
class station_shift(models.Model):
    description=models.CharField(max_length=255,null=True,db_column='description')
    heure_debut=models.TimeField(null=True,db_column='heure_debut')
    heure_fin=models.TimeField(null=True,db_column='heure_fin')
    code_societe=models.CharField(max_length=255,null=True,db_column='code_societe')
    class Meta:
        # managed:False
        db_table = 'station_shift'
    def __str__(self):
        return self.description 

