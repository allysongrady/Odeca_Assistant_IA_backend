from django.db import models
from station_app.modules.station_station.models import station_station

class syst_capteur(models.Model):
    # statut_id = models.ForeignKey(station_station, on_delete=models.CASCADE, null=True, db_column='statut_id')
    statut_id=models.SmallIntegerField(null=True,db_column='statut_id')
    description=models.TextField(null=True, db_column="description")
    uid=models.CharField(max_length=255, null=True, db_column="uid")
    date_insertion = models.DateTimeField(auto_now_add=True, db_column="date_insertion")

    

    class Meta:
        db_table = 'syst_capteur'

    def __str__(self):
        return str(self.id)
    
    
    