from django.db import models
from ..starlink_type_client.models import StarlinkTypeClient
from ..starlink_client_nature.models import StarlinkClientNature
# from gestionUtilisateur.modules.admin_user.models import admin_user_new

from ..starlink_canaux.models import StarlinkCanaux

from localisation_app.modules.provinces.models import syst_provinces, syst_provinces_old
from localisation_app.modules.communes.models import syst_communes, syst_communes_old
from localisation_app.modules.zones.models import syst_zones, syst_zones_old
from localisation_app.modules.collines.models import syst_collines, syst_collines_old

class StarlinkClient(models.Model):
    id = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=255, null=True, blank=True,db_column="nom")
    type_client = models.ForeignKey(
        StarlinkTypeClient, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True,
        db_column='type_client'
    )
    # creer_par = models.ForeignKey(
    #     admin_user_new,
    #     on_delete=models.CASCADE, 
    #     null=True, 
    #     blank=True,
    #     db_column='creer_par'
    # )
    referral_source_id = models.ForeignKey(
        StarlinkCanaux,
        on_delete=models.CASCADE, 
        null=True, 
        blank=True,
        db_column='referral_source_id'
    )
   
    creer_par = models.IntegerField(null=True, blank=True,db_column="creer_par")  
    telephone = models.CharField(max_length=255, null=True, blank=True)
    email = models.EmailField(max_length=255, null=True, blank=True, db_column="email")
    code = models.CharField(max_length=100, null=True, blank=True)
    personne_contact = models.CharField(max_length=255, null=True, blank=True)
    nature_client_id = models.ForeignKey(
        StarlinkClientNature,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column='nature_client_id',
        related_name='clients'
    )
    nif = models.CharField(max_length=255, null=True, blank=True,unique=True)
    code_new = models.CharField(max_length=255, null=True, blank=True, unique=True)
    adresse = models.CharField(max_length=255, null=True, blank=True)

    # province_id = models.IntegerField(null=True, blank=True)
    # commune_id = models.IntegerField(null=True, blank=True)
    # zone_id = models.IntegerField(null=True, blank=True)
    # colline_id = models.IntegerField(null=True, blank=True)
    
    province_id=models.ForeignKey(syst_provinces, on_delete=models.CASCADE, blank=True, null=True, db_column='province_id')
    commune_id=models.ForeignKey(syst_communes, on_delete=models.CASCADE, blank=True, null=True, db_column='commune_id')
    zone_id=models.ForeignKey(syst_zones, on_delete=models.CASCADE, blank=True, null=True, db_column='zone_id')
    colline_id=models.ForeignKey(syst_collines, on_delete=models.CASCADE, blank=True, null=True,db_column='colline_id')
    
    sens_id = models.IntegerField(null=True, blank=True)
    canal_id = models.IntegerField(null=True, blank=True)

    # Flags "non communiqué" (stockés en integer côté DB, 0/1)
    telephone_non_communique = models.IntegerField(null=True, blank=True, default=0)
    email_non_communique = models.IntegerField(null=True, blank=True, default=0)
    nif_non_communique = models.IntegerField(null=True, blank=True, default=0)

    # Champs de référence (personne référente si les infos ci-dessus manquent)
    reference_nom = models.CharField(max_length=100, null=True, blank=True)
    reference_email = models.CharField(max_length=100, null=True, blank=True)
    reference_telephone = models.CharField(max_length=100, null=True, blank=True)
    is_active=models.BooleanField(default=True,db_column="is_active")    
    class Meta:
        db_table = 'starlink_client'
        managed = False  # Django ne gère pas la table (elle existe déjà)
    
    def __str__(self):
        return self.nom or f"Client {self.id}"