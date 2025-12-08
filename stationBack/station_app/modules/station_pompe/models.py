from django.db import models
from station_app.modules.station_citerne.models import station_citerne
from gestionUtilisateur.models import admin_user

class station_pompe(models.Model):
    reference=models.CharField(max_length=50, null=True, db_column="reference")
    statut=models.CharField(max_length=20, null=True, db_column="statut")
    citerne_id = models.ForeignKey(station_citerne, on_delete=models.CASCADE, null=True, db_column='citerne_id')
    user_id = models.ForeignKey(admin_user, on_delete=models.CASCADE, null=True, db_column='user_id')
    debit=models.FloatField(null=True, db_column="debit")
    code_societe = models.CharField(max_length=100,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_column="created_at")
    updated_at = models.DateTimeField(null=True, db_column="updated_at")

    

    class Meta:
        db_table = 'station_pompe'

    def __str__(self):
        return str(self.id)
    
    
    