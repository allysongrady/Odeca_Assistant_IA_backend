from django.db import models
from django.conf import settings
from ..starlink_abonnement_paiement.models import starlink_abonnement_paiement


class StarlinkHistoriquePaiement(models.Model):
    id = models.AutoField(primary_key=True)
    paiement_id = models.ForeignKey(
        starlink_abonnement_paiement,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        db_column='paiement_id',
        related_name='historiques'
    )
    user_id = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        db_column='user_id',
        related_name='historiques_paiement'
    )
    commentaire = models.TextField(blank=True, null=True)
    date_insertion = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    date_validation = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'starlink_historique_paiement'
        managed = False
        ordering = ['-date_insertion']

    def __str__(self):
        return f"Historique paiement #{self.paiement_id_id} - {self.date_insertion}"
