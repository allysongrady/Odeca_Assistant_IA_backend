from django.db import models
from gestionUtilisateur.models import admin_user
from station_app.modules.station_pompe_index_initial.models import station_pompe_index_initial

class station_pompe_index_final(models.Model):
    id = models.BigAutoField(primary_key=True)
    index_initial_id = models.ForeignKey(station_pompe_index_initial,on_delete=models.SET_NULL,null=True,db_column='index_initial_id')
    photo = models.ImageField(upload_to="pompe_FL/photos/",max_length=255,db_column="photo")
    user_id = models.ForeignKey(admin_user, on_delete=models.SET_NULL, null=True, db_column='user_id')
    index_final = models.FloatField(null=True, blank=True)
    volume_vendu = models.FloatField(null=True, blank=True)
    montant_auto = models.FloatField(null=True, blank=True)
    montant_reel = models.FloatField(null=True, blank=True)
    manquant = models.FloatField(null=True, blank=True)
    commentaire = models.TextField(null=True, blank=True)
    code_societe = models.CharField(max_length=100,null=True,blank=True)
    date_insertion = models.DateTimeField(auto_now_add=True,null=True, blank=True)
    is_manquant = models.SmallIntegerField(default=0)

    class Meta:
        db_table = 'station_pompe_index_final'

    def __str__(self):
        return str(self.id)
