from django.apps import apps
from django.db import models
from ..starlink_facture.models import starlink_facture


class starlink_facture_autre_frais(models.Model):
    id = models.AutoField(primary_key=True)
    autre_frais_id = models.IntegerField(db_column="autre_frais_id")
    facture_id = models.ForeignKey(
        starlink_facture,
        on_delete=models.CASCADE,
        db_column="facture_id"
    )
    montant = models.CharField(max_length=255, db_column="montant")

    class Meta:
        db_table = '"starlink"."starlink_facture_autre_frais"'
        verbose_name = "Starlink Facture Autre Frais"
        verbose_name_plural = "Starlink Facture Autres Frais"

    def __str__(self):
        return f"Facture {self.facture_id} - Autre Frais {self.autre_frais_id}"

    @property
    def autre_frais_instance(self):
        return apps.get_model(
            "starlink_app", "StarlinkAutreFrais"
        ).objects.filter(autre_frais_id=self.autre_frais_id).first()
