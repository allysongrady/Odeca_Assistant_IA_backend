from django.db import models

from starlink_app.modules.starlink_autre_frais.models import StarlinkAutreFrais
from starlink_app.modules.starlink_proforma_client.models import starlink_proforma_client


class StarlinkProformaAutreFrais(models.Model):
    id = models.AutoField(
        primary_key=True,
        db_column="id"
    )

    autre_frais_id = models.ForeignKey(
      StarlinkAutreFrais,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column='autre_frais_id'
    )

    id_proformat_client = models.ForeignKey(
        starlink_proforma_client,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column='id_proformat_client'
    )

    montant = models.CharField(
        max_length=50,
        null=False,
        blank=True,
        db_column="montant"
    )

    class Meta:
        db_table = "starlink_proforma_autre_frais"
        managed = True

    def __str__(self):
        return f"frais {self.autre_frais_id} ({self.montant or 'N/A'})"