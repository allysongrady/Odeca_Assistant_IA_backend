from django.db import models
from nyakiriza_app.modules.fiche_acceptation.models import FicheAcceptation
from nyakiriza_app.modules.installateur.models import Installateur

class FicheInstallateur(models.Model):
    fiche_installateur_id=models.BigAutoField(
            primary_key=True, db_column="fiche_installateur_id"
        )
    fiche_id = models.ForeignKey(
        FicheAcceptation,
        on_delete=models.CASCADE,
        db_column="fiche_id",
        related_name="fiche_installateurs"
    )
    installateur_id = models.ForeignKey(
        Installateur,
        on_delete=models.RESTRICT,
        db_column="installateur_id",
        related_name="fiche_installateurs"
    )
    nom_autre = models.CharField(max_length=180, blank=True, null=True, db_column="nom_autre")
    entreprise_autre = models.CharField(max_length=180, blank=True, null=True, db_column="entreprise_autre")
    est_principal = models.BooleanField(default=True, db_column="est_principal")
    created_at = models.DateTimeField(auto_now_add=True, db_column="created_at")

    class Meta:
        managed = False
        db_table = "fiche_installateur"
        unique_together = (("fiche_id", "installateur_id"),)