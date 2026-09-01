from django.apps import apps
from django.db import models
from ..starlink_facture.models import starlink_facture


class starlink_facture_kit(models.Model):
    id_facture_kit = models.AutoField(primary_key=True)
    facture_id = models.ForeignKey(
        starlink_facture,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="facture_id"
    )
    kit_id = models.IntegerField(null=True, blank=True, db_column="kit_id")
    quantite = models.IntegerField(default=1, db_column="quantite")
    date_insertion = models.DateTimeField(
        auto_now_add=True,
        null=True,
        blank=True,
        db_column="date_insertion"
    )

    class Meta:
        db_table = '"starlink"."starlink_facture_kit"'
        verbose_name = "Starlink Facture Kit"
        verbose_name_plural = "Starlink Facture Kits"

    def __str__(self):
        return f"Facture {self.facture_id} - Kit {self.kit_id} (Qty: {self.quantite})"

    @property
    def kit_instance(self):
        return apps.get_model(
            "starlink_app", "StarlinkTypeKit"
        ).objects.filter(pk=self.kit_id).first()
