from django.db import models
from django.conf import settings

from starlink_app.modules.starlink_recouvrement.models import StarlinkRecouvrement
from ..starlink_client.models import StarlinkClient
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from ..starlink_echeance.models import StarlinkEcheance
from ..starlink_statut_validation_paiement.models import StarlinkStatutValidationPaiement
from ..starlink_facture.models import starlink_facture
from ..starlink_type_abonnement.models import StarlinkTypeAbonnement


class starlink_abonnement_paiement(models.Model):
    id = models.AutoField(primary_key=True)
    date_insertion = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    client_id = models.ForeignKey(
        StarlinkClient,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        db_column='client_id'
    )
    code_client = models.CharField(max_length=255, blank=True, null=True)
    type_abonnement_id = models.ForeignKey(StarlinkTypeAbonnement, on_delete=models.CASCADE, blank=True, null=True, db_column='type_abonnement_id')
    montant = models.FloatField(blank=True, null=True)
    path = models.FileField(upload_to='path_document_payement/', null=True, blank=True, db_column='path')
    commentaire = models.CharField(max_length=500, blank=True, null=True)
    user_id = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        db_column='user_id'
    )
    client_kit_abonnement_id = models.ForeignKey(
        StarlinkClientKitAbonnement,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        db_column='client_kit_abonnement_id'
    )
    echeance_id = models.ForeignKey(
        StarlinkEcheance,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        db_column='echeance_id'
    )
    statut_validation_paiement_id = models.ForeignKey(
        StarlinkStatutValidationPaiement,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        db_column='statut_validation_paiement_id'
    )
    source = models.SmallIntegerField(blank=True, null=True, help_text="Source du paiement")
    num_facture = models.CharField(max_length=50, blank=True, null=True)
    facture_id = models.ForeignKey(
        starlink_facture,
        on_delete=models.DO_NOTHING,
        blank=True,
        null=True,
        db_column='facture_id',
        related_name='paiements'
    )
    recouvrement_id = models.ForeignKey(
        StarlinkRecouvrement,
        on_delete=models.DO_NOTHING,
        blank=True,
        null=True,
        db_column='recouvrement_id',
        related_name='recouvrement_paiements'
    )


    class Meta:
        db_table = 'starlink_abonnement_paiement'
        ordering = ['-date_insertion']

    def __str__(self):
        if self.client_kit_abonnement_id:
            return f"Paiement {self.client_kit_abonnement_id} - {self.montant}" if self.montant else f"Paiement {self.id}"
        return f"Paiement {self.code_client} - {self.montant}" if self.code_client and self.montant else f"Paiement {self.id}"
