from django.db import models
from ..starlink_facture.models import starlink_facture
from ..starlink_echeance.models import StarlinkEcheance


class starlink_facture_echeance(models.Model):
    """Table de jonction Facture ↔ Écheances (relation M:N)."""
    id = models.AutoField(primary_key=True)
    facture_id = models.ForeignKey(
        starlink_facture,
        on_delete=models.CASCADE,
        db_column="facture_id",
        related_name="facture_echeances",
    )
    echeance_id = models.ForeignKey(
        StarlinkEcheance,
        on_delete=models.CASCADE,
        db_column="echeance_id",
        related_name="facture_echeances",
    )

    class Meta:
        db_table = '"starlink"."starlink_facture_echeance"'
        managed = False
        unique_together = [("facture_id", "echeance_id")]

    def __str__(self):
        return f"Facture {self.facture_id_id} - Écheance {self.echeance_id_id}"
