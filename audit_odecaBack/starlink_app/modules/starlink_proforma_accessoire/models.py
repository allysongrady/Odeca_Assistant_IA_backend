from django.db import models
from starlink_app.modules.starlink_proforma_client.models import starlink_proforma_client


class starlink_proforma_accessoire(models.Model):
    id_proforma_accessoire = models.AutoField(primary_key=True)
    id_proformat_client = models.ForeignKey(
        starlink_proforma_client,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column='id_proformat_client'
    )
    accessoire_id = models.IntegerField(null=True, blank=True)
    quantite = models.IntegerField(null=True, blank=True)
    date_insertion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = '"starlink"."starlink_proforma_accessoire"'
        verbose_name = "Starlink Proforma Accessoire"
        verbose_name_plural = "Starlink Proforma Accessoires"

    def __str__(self):
        return f"Accessoire {self.id_proforma_accessoire} - Qty: {self.quantite}"
