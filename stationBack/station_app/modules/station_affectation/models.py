from django.db import models
from gestionUtilisateur.models import admin_user
from station_app.modules.station_pompe.models import station_pompe
from station_app.modules.station_shift.models import station_shift

class station_affectation(models.Model):
    id=models.AutoField(primary_key=True)
    shift_id = models.ForeignKey(station_shift, on_delete=models.SET_NULL, null=True, db_column='shift_id')
    pompe_id=models.ForeignKey(station_pompe, on_delete=models.SET_NULL, null=True, db_column='pompe_id')
    pompiste_id=models.ForeignKey(admin_user, on_delete=models.SET_NULL, null=True, db_column='pompiste_id')
    code_societe = models.CharField(max_length=100,null=True,blank=True)
    date_insertion = models.DateTimeField(auto_now_add=True, db_column="date_insertion")

    class Meta:
        db_table = 'station_affectation'

    def __str__(self):
        return str(self.id)
    
    
    