from django.apps import apps
from django.db import models
from ..starlink_facture_type.models import starlink_facture_type
from ..starlink_facture_statut.models import starlink_facture_statut
from ..starlink_client.models import StarlinkClient
from starlink_app.modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from starlink_app.modules.starlink_echeance.models import StarlinkEcheance
from starlink_app.modules.starlink_proforma_client.models import starlink_proforma_client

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
    num_facture=models.CharField(max_length=50,db_column="num_facture",unique=True)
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
    client_id = models.ForeignKey(StarlinkClient,on_delete=models.CASCADE,db_column="client_id")
    type_facture_id = models.ForeignKey(starlink_facture_type,on_delete=models.CASCADE,db_column="type_facture_id")
    statut_id = models.ForeignKey(starlink_facture_statut,on_delete=models.CASCADE,db_column="statut_id")
    abonnement_id = models.ForeignKey(
        StarlinkClientKitAbonnement,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="abonnement_id",
        related_name="factures_abonnement",
    )
    echeance_id = models.ForeignKey(StarlinkEcheance,on_delete=models.CASCADE,null=True,blank=True,db_column="echeance_id")
    # site_id = models.CharField(max_length=255, null=True, blank=True, db_column="site_id")
    site_id = models.ForeignKey(
        StarlinkClientKitAbonnement,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="site_id",
        related_name="factures_site",
    )
    code_client = models.CharField(max_length=255, null=True, blank=True, db_column="code_client")
    nom_client = models.CharField(max_length=255, null=True, blank=True, db_column="nom_client")
    person_contact = models.CharField(max_length=255, null=True, blank=True, db_column="person_contact")
    adresse = models.CharField(max_length=255, null=True, blank=True, db_column="adresse")
    nif = models.CharField(max_length=50, null=True, blank=True, db_column="nif")
    telephone_client = models.CharField(max_length=30, null=True, blank=True, db_column="telephone_client")
    email_client = models.CharField(max_length=255, null=True, blank=True, db_column="email_client")
    is_survey = models.SmallIntegerField(default=0, db_column="is_survey")
    is_installation = models.SmallIntegerField(null=True, blank=True, db_column="is_installation")
    is_support = models.SmallIntegerField(null=True, blank=True, db_column="is_support")
    is_ott = models.SmallIntegerField(null=True, blank=True, db_column="is_ott")
    is_support_original = models.FloatField(null=True, blank=True, db_column="is_support_original")
    has_remise = models.BooleanField(default=False, db_column="has_remise")
    remise = models.FloatField(null=True, blank=True, db_column="remise")
    montant = models.DecimalField(max_digits=12, decimal_places=2, db_column="montant")
    montant_payer = models.FloatField(null=True,blank=True,db_column="montant_payer")
    is_integre_obr = models.BooleanField(default=False, db_column="is_integre_obr")
    invoice_identifier = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        db_column="invoice_identifier",
    )
    proforma_client = models.ForeignKey(
        starlink_proforma_client,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="proforma_client_id",
        related_name="factures",
    )

    @property
    def kits(self):
        return apps.get_model(
            "starlink_app", "starlink_facture_kit"
        ).objects.filter(facture_id=self.pk)

    @property
    def extensions(self):
        return apps.get_model(
            "starlink_app", "starlink_facture_extension"
        ).objects.filter(facture_id=self.pk)

    @property
    def accessoires(self):
        return apps.get_model(
            "starlink_app", "starlink_facture_accessoire"
        ).objects.filter(facture_id=self.pk)

    @property
    def autres_frais(self):
        return apps.get_model(
            "starlink_app", "starlink_facture_autre_frais"
        ).objects.filter(facture_id=self.pk)

    @property
    def abonnements(self):
        return apps.get_model(
            "starlink_app", "starlink_facture_abonnement"
        ).objects.filter(facture_id=self.pk)
  
    class Meta:
        db_table = '"starlink"."starlink_facture"'
        managed = False
