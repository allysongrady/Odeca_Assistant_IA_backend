from django.db import models
from starlink_app.modules.starlink_proforma_client.models import starlink_proforma_client


class starlink_proforma_abonnement(models.Model):
    id_proforma_abonnement = models.AutoField(primary_key=True)
    id_proformat_client = models.ForeignKey(
        starlink_proforma_client,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column='id_proformat_client'
    )
    abonnement_id = models.IntegerField(null=True, blank=True)
    quantite = models.IntegerField(null=True, blank=True)
    periode = models.IntegerField(null=True, blank=True)
    date_debut = models.DateTimeField(null=True, blank=True)
    date_fin = models.DateTimeField(null=True, blank=True)
    date_insertion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = '"starlink"."starlink_proforma_abonnement"'
        verbose_name = "Starlink Proforma Abonnement"
        verbose_name_plural = "Starlink Proforma Abonnements"

    def __str__(self):
        return f"Abonnement {self.id_proforma_abonnement} - Période: {self.periode}"
