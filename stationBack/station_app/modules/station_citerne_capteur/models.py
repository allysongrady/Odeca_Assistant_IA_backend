from django.db import models
from station_app.modules.station_citerne.models import station_citerne
from station_app.modules.syst_capteur.models import syst_capteur

class station_citerne_capteur(models.Model):
    citerne_id = models.ForeignKey(station_citerne, on_delete=models.CASCADE, null=True, db_column='citerne_id')
    capteur_id=models.ForeignKey(syst_capteur, on_delete=models.CASCADE, null=True, db_column='capteur_id')
    is_actif=models.SmallIntegerField(default=1, db_column="is_actif")
    code_societe = models.CharField(max_length=100,null=True,blank=True)
    

    class Meta:
        db_table = 'station_citerne_capteur'

    def __str__(self):
        return str(self.id)
    
    
    