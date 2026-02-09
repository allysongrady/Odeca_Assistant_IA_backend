from django.db import models
from starlink_app.modules.starlink_proforma_client.models import starlink_proforma_client


class starlink_proforma_kit(models.Model):
    id_proforma_kit = models.AutoField(primary_key=True)
    id_proformat_client = models.ForeignKey(
        starlink_proforma_client,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column='id_proformat_client'
    )
    kit_id = models.IntegerField(null=True, blank=True)
    quantite = models.IntegerField(default=1)
    date_insertion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = '"starlink"."starlink_proforma_kit"'
        verbose_name = "Starlink Proforma Kit"
        verbose_name_plural = "Starlink Proforma Kits"

    def __str__(self):
        return f"Kit {self.id_proforma_kit} - Qty: {self.quantite}"
