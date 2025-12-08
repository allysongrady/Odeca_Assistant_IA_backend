from django.db import models
from station_app.modules.station_station.models import station_station
from station_app.modules.syst_produit.models import syst_produit

class station_citerne(models.Model):
    station_id = models.ForeignKey(station_station, on_delete=models.CASCADE, null=True, db_column='station_id')
    description=models.TextField(null=True, db_column="description")
    capacite=models.FloatField(null=True, db_column="capacite")
    produit_id=models.ForeignKey(syst_produit, on_delete=models.CASCADE, null=True, db_column='produit_id')
    seuil_alerte=models.FloatField(null=True, db_column="seuil_alerte")
    seuil_critique=models.FloatField(null=True, db_column="seuil_critique")
    code_societe = models.CharField(max_length=100,null=True,blank=True)
    date_insertion = models.DateTimeField(auto_now_add=True, db_column="date_insertion")

    

    class Meta:
        db_table = 'station_citerne'

    def __str__(self):
        return str(self.id)
    
    
    