from django.db import models
from station_app.modules.station_citerne.models import station_citerne

class station_citerne_stock(models.Model):
    id = models.BigAutoField(primary_key=True)
    citerne_id = models.ForeignKey(station_citerne, on_delete=models.CASCADE, null=True, db_column='citerne_id')
    qte_theorique = models.FloatField(null=True, blank=True)
    qte_reel = models.FloatField(null=True, blank=True,default=0)
    code_societe=models.CharField(max_length=100,null=True,db_column='code_societe')

    class Meta:
        db_table = "station_citerne_stock"
