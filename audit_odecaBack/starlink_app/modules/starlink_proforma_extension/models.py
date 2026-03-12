from django.db import models

from starlink_app.modules.starlink_extension_materiels.models import StarlinkExtensionMateriels
from starlink_app.modules.starlink_proforma_client.models import starlink_proforma_client


class StarlinkProformaExtension(models.Model):
    id = models.AutoField(
        primary_key=True,
        db_column="id"
    )

    materiel_id = models.ForeignKey(
      StarlinkExtensionMateriels,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column='materiel_id'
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

    quantite = models.IntegerField(
        null=True,
        blank=True,
        db_column="quantite"
    )

    class Meta:
        db_table = "starlink_proforma_extension"
        managed = True

    def __str__(self):
        return f"frais {self.materiel_id} ({self.montant or 'N/A'})"