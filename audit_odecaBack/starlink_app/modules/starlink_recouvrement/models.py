from django.db import models
from ..starlink_client.models import StarlinkClient
from ..starlink_type_recouvrement.models import StarlinkTypeRecouvrement


class StarlinkRecouvrement(models.Model):
    id = models.BigAutoField(primary_key=True, db_column='id')
    nom = models.CharField(max_length=255, null=True, blank=True, db_column='nom')
    mois = models.CharField(max_length=50, null=True, blank=True, db_column='mois')
    type_recouvrement_id = models.ForeignKey(
        StarlinkTypeRecouvrement,
        on_delete=models.DO_NOTHING,
        null=True,
        blank=True,
        db_column='type_recouvrement_id'
    )
    periode = models.CharField(max_length=150, null=True, blank=True, db_column='periode')
    montant_du = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True, db_column='montant_du')
    montant_paye = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True, db_column='montant_paye')
    date_paiement = models.DateField(null=True, blank=True, db_column='date_paiement')
    montant_rembourse = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True, db_column='montant_rembourse')
    date_remboursement = models.DateField(null=True, blank=True, db_column='date_remboursement')
    code = models.CharField(max_length=50, null=True, blank=True, db_column='code')
    client_id = models.ForeignKey(
        StarlinkClient,
        on_delete=models.DO_NOTHING,
        null=True,
        blank=True,
        db_column='client_id'
    )
    created_at = models.DateTimeField(auto_now_add=True, db_column='created_at')

    class Meta:
        db_table = 'starlink_recouvrement'
        managed = False
        ordering = ['-created_at']

    def __str__(self):
        return self.nom or f"Recouvrement {self.id}"
