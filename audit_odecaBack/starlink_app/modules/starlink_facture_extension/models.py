from django.apps import apps
from django.db import models
from ..starlink_facture.models import starlink_facture


class starlink_facture_extension(models.Model):
    id = models.AutoField(primary_key=True)
    materiel_id = models.IntegerField(db_column="materiel_id")
    facture_id = models.ForeignKey(
        starlink_facture,
        on_delete=models.CASCADE,
        db_column="facture_id"
    )
    montant = models.CharField(max_length=255, null=True, blank=True, db_column="montant")
    quantite = models.IntegerField(null=True, blank=True, db_column="quantite")
    puissance = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, db_column="puissance")

    class Meta:
        db_table = '"starlink"."starlink_facture_extension"'
        verbose_name = "Starlink Facture Extension"
        verbose_name_plural = "Starlink Facture Extensions"

    def __str__(self):
        return f"Facture {self.facture_id} - Extension {self.materiel_id}"

    @property
    def materiel_instance(self):
        return apps.get_model(
            "starlink_app", "StarlinkExtensionMateriels"
        ).objects.filter(materiel_id=self.materiel_id).first()
