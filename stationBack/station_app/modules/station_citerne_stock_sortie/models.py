from django.db import models
from gestionUtilisateur.models import admin_user
from station_app.modules.station_citerne.models import station_citerne

class station_citerne_stock_sortie(models.Model):
    id = models.BigAutoField(primary_key=True)
    citerne_id = models.ForeignKey(station_citerne, on_delete=models.CASCADE, null=True, db_column='citerne_id')
    qte_initiale = models.FloatField(default=0)
    qte_apro = models.FloatField(null=True, blank=True)
    qte_finale = models.FloatField(null=True, blank=True)
    code_societe=models.CharField(max_length=100,null=True,db_column='code_societe')
    qte_reelle = models.FloatField(null=True, blank=True,default=0)
    date_insertion = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    user_id = models.ForeignKey(admin_user, on_delete=models.CASCADE, null=True, db_column='user_id')

    class Meta:
        db_table = "station_citerne_stock_sortie"
