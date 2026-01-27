from django.db import models
from django.conf import settings
from ..starlink_client.models import StarlinkClient
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement

class StarlinkAbonnementPaiement(models.Model):
    id = models.AutoField(primary_key=True)
    date_insertion = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    client = models.ForeignKey(StarlinkClient, on_delete=models.CASCADE, blank=True, null=True, db_column='client_id')
    code_client = models.CharField(max_length=255, blank=True, null=True)
    date_debut = models.DateField(blank=True, null=True)
    date_fin = models.DateField(blank=True, null=True)
    montant = models.FloatField(blank=True, null=True)
    path = models.CharField(max_length=500, blank=True, null=True)
    commentaire = models.CharField(max_length=500, blank=True, null=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, blank=True, null=True, db_column='user_id')
    client_kit_abonnement = models.ForeignKey(StarlinkClientKitAbonnement, on_delete=models.CASCADE, blank=True, null=True, db_column='client_kit_abonnement_id')

    class Meta:
        db_table = 'starlink_abonnement_paiement'
        ordering = ['-date_insertion']

    def __str__(self):
        if self.client_kit_abonnement:
            return f"Paiement {self.client_kit_abonnement} - {self.montant}€" if self.montant else f"Paiement {self.id}"
        return f"Paiement {self.code_client} - {self.montant}€" if self.code_client and self.montant else f"Paiement {self.id}"