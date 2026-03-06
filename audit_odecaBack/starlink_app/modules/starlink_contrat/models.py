from django.db import models
from ..starlink_type_kit.models import StarlinkTypeKit
from ..starlink_type_abonnement.models import StarlinkTypeAbonnement
from ..starlink_client.models import StarlinkClient
from gestionUtilisateur.modules.admin_user.models import admin_user_new

class starlink_contrat(models.Model):
    id = models.AutoField(primary_key=True)
    type_contrat_id = models.IntegerField()
    type_kit_id = models.ForeignKey(StarlinkTypeKit,on_delete=models.SET_NULL,null=True,blank=True,db_column="type_kit_id")
    type_abonnement_id = models.ForeignKey(StarlinkTypeAbonnement,on_delete=models.SET_NULL,null=True,blank=True,db_column="type_abonnement_id")
    client_id = models.ForeignKey(StarlinkClient,on_delete=models.SET_NULL,null=True,blank=True,db_column="client_id")
    client_representant = models.CharField(max_length=255)
    client_representant_fonction = models.CharField(max_length=255)
    user_id = models.ForeignKey(admin_user_new,on_delete=models.SET_NULL,null=True,blank=True,db_column="user_id")
    date_insertion = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    date_contrat = models.DateField(null=True, blank=True)

    class Meta:
        db_table = "starlink_contrat"
