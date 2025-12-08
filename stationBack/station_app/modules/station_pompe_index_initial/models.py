from django.db import models
from gestionUtilisateur.models import admin_user
from station_app.modules.station_affectation.models import station_affectation

class station_pompe_index_initial(models.Model):
    id = models.BigAutoField(primary_key=True)
    index_initial = models.FloatField(null=True, blank=True)
    photo = models.ImageField(upload_to="pompe_index/photos/",max_length=255,db_column="photo")
    user_id = models.ForeignKey(admin_user, on_delete=models.SET_NULL, null=True, db_column='user_id')
    date_insertion = models.DateTimeField(auto_now_add=True,null=True, blank=True) 
    is_cloture = models.SmallIntegerField(default=0)
    code_societe = models.CharField(max_length=100,null=True,blank=True)
    affectation_id = models.ForeignKey(station_affectation, on_delete=models.CASCADE, db_column='affectation_id')

    class Meta:
        db_table = 'station_pompe_index_initial'

    def __str__(self):
        return str(self.id)
