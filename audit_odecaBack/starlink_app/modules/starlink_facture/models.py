from django.db import models
from ..starlink_facture_type.models import starlink_facture_type
from ..starlink_facture_statut.models import starlink_facture_statut
from ..starlink_client.models import StarlinkClient
from starlink_app.modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from starlink_app.modules.starlink_echeance.models import StarlinkEcheance

from datetime import date

def upload_preuve_paiement(instance, filename):
    today = date.today()
    folder = today.strftime("preuve_paiement_%d_%m_%Y")
    return f"{folder}/{filename}"
def upload_path_facture(instance, filename):
    today = date.today()
    folder = today.strftime("facture_%d_%m_%Y")
    return f"{folder}/{filename}"

#============================================================================

class starlink_facture(models.Model):
    id = models.AutoField(primary_key=True)
    num_facture=models.CharField(max_length=50,db_column="num_facture",null=True,blank=True)
    preuve_paiement = models.FileField(
        upload_to=upload_preuve_paiement,
        null=True,
        blank=True,
        db_column="preuve_paiement"
    )
    path_facture = models.FileField(
        upload_to=upload_path_facture,
        null=True,
        blank=True,
        db_column="path_facture"
    )
    date_insertion = models.DateTimeField(auto_now_add=True, blank=True, null=True,db_column="date_insertion")
    date_paiement = models.DateTimeField(null=True, blank=True,db_column="date_paiement")
    date_notification = models.DateTimeField(null=True, blank=True,db_column="date_notification")
    date_echeance = models.DateField(null=True, blank=True,db_column="date_echeance")
    client_id = models.ForeignKey(StarlinkClient,on_delete=models.CASCADE,null=True,blank=True,db_column="client_id")
    type_facture_id = models.ForeignKey(starlink_facture_type,on_delete=models.CASCADE,null=True,blank=True,db_column="type_facture_id")
    statut_id = models.ForeignKey(starlink_facture_statut,on_delete=models.CASCADE,null=True,blank=True,db_column="statut_id")
    abonnement_id = models.ForeignKey(StarlinkClientKitAbonnement,on_delete=models.CASCADE,null=True,blank=True,db_column="abonnement_id")
    echeance_id = models.ForeignKey(StarlinkEcheance,on_delete=models.CASCADE,null=True,blank=True,db_column="echeance_id")
    montant = models.FloatField(null=True,blank=True,db_column="montant")
    montant_payer = models.FloatField(null=True,blank=True,db_column="montant_payer")
    is_integre_obr = models.BooleanField(default=False, db_column="is_integre_obr")
    invoice_identifier = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        db_column="invoice_identifier",
    )
  
    class Meta:
        db_table = "starlink_facture"
