from django.apps import apps
from django.db import models
from ..starlink_facture.models import starlink_facture


class starlink_facture_abonnement(models.Model):
    id_facture_abonnement = models.AutoField(primary_key=True)
    facture_id = models.ForeignKey(
        starlink_facture,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="facture_id"
    )
    abonnement_id = models.IntegerField(null=True, blank=True, db_column="abonnement_id")
    quantite = models.IntegerField(null=True, blank=True, db_column="quantite")
    periode = models.IntegerField(null=True, blank=True, db_column="periode")
    date_debut = models.DateTimeField(null=True, blank=True, db_column="date_debut")
    date_fin = models.DateTimeField(null=True, blank=True, db_column="date_fin")
    date_insertion = models.DateTimeField(
        auto_now_add=True,
        null=True,
        blank=True,
        db_column="date_insertion"
    )

    class Meta:
        db_table = '"starlink"."starlink_facture_abonnement"'
        verbose_name = "Starlink Facture Abonnement"
        verbose_name_plural = "Starlink Facture Abonnements"

    def __str__(self):
        return f"Facture {self.facture_id} - Abonnement {self.abonnement_id}"

    @property
    def abonnement_instance(self):
        return apps.get_model(
            "starlink_app", "StarlinkTypeAbonnement"
        ).objects.filter(pk=self.abonnement_id).first()
