from django.db import models
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from ..starlink_client.models import StarlinkClient


class StarlinkConversionProspect(models.Model):
    id = models.AutoField(primary_key=True)
    client_id = models.ForeignKey(
        StarlinkClient,
        on_delete=models.DO_NOTHING,
        db_column="client_id",
        related_name="conversions_prospect",
    )
    user_id = models.ForeignKey(
        admin_user_new,
        on_delete=models.DO_NOTHING,
        db_column="user_id",
        related_name="conversions_prospect",
    )
    date_conversion = models.DateTimeField(db_column="date_conversion", auto_now_add=True)
    type_justificatif = models.IntegerField(db_column="type_justificatif")
    numero_justificatif = models.CharField(max_length=100, null=True, blank=True, db_column="numero_justificatif")
    fichier_justificatif = models.FileField(upload_to="conversion_prospect_justificatifs/", max_length=255, null=True, blank=True, db_column="fichier_justificatif")
    commentaire = models.TextField(null=True, blank=True, db_column="commentaire")
    created_at = models.DateTimeField(db_column="created_at", auto_now_add=True)

    class Meta:
        db_table = "starlink_conversion_prospect"
        managed = False
        ordering = ["-id"]

    def __str__(self):
        return f"Conversion prospect {self.id}"
