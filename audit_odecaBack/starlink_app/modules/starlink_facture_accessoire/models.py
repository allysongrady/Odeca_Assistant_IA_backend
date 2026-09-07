from django.db import models
from ..starlink_facture.models import starlink_facture


class starlink_facture_accessoire(models.Model):
    id_facture_accessoire = models.AutoField(primary_key=True)
    facture_id = models.ForeignKey(
        starlink_facture,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="facture_id"
    )
    accessoire_id = models.IntegerField(null=True, blank=True, db_column="accessoire_id")
    quantite = models.IntegerField(null=True, blank=True, db_column="quantite")
    date_insertion = models.DateTimeField(
        auto_now_add=True,
        null=True,
        blank=True,
        db_column="date_insertion"
    )

    class Meta:
        db_table = '"starlink"."starlink_facture_accessoire"'
        verbose_name = "Starlink Facture Accessoire"
        verbose_name_plural = "Starlink Facture Accessoires"

    def __str__(self):
        return f"Facture {self.facture_id} - Accessoire {self.accessoire_id}"
