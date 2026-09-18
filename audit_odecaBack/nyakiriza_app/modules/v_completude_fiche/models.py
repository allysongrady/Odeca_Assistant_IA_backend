from django.db import models


class VCompletudeFiche(models.Model):
    fiche_id = models.UUIDField(primary_key=True, db_column="fiche_id")
    controles_attendus = models.BigIntegerField(db_column="controles_attendus")
    controles_renseignes = models.BigIntegerField(
        db_column="controles_renseignes"
    )
    photos_obligatoires = models.BigIntegerField(
        db_column="photos_obligatoires"
    )
    photos_obligatoires_recues = models.BigIntegerField(
        db_column="photos_obligatoires_recues"
    )
    signatures_attendues = models.BigIntegerField(
        db_column="signatures_attendues"
    )
    signatures_recues = models.BigIntegerField(db_column="signatures_recues")

    class Meta:
        managed = False
        db_table = "v_completude_fiche"