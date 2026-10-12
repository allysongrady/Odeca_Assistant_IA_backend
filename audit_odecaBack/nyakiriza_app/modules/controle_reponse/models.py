from django.db import models
from nyakiriza_app.modules.fiche_acceptation.models import FicheAcceptation
from nyakiriza_app.modules.controle_catalogue.models import ControleCatalogue # selon le nom de votre app catalogue

class ControleReponse(models.Model):
    reponse_id=models.BigAutoField(
        primary_key=True, db_column="reponse_id"
    )
    fiche_id = models.ForeignKey(
        FicheAcceptation,
        on_delete=models.CASCADE,
        db_column="fiche_id",
        related_name="controle_reponses"
    )
    controle_id = models.ForeignKey(
        ControleCatalogue,
        on_delete=models.RESTRICT,
        db_column="controle_id",
        related_name="reponses"
    )
    resultat = models.CharField(max_length=10, db_column="resultat")
    observation = models.TextField(blank=True, null=True, db_column="observation")
    action_corrective = models.TextField(blank=True, null=True, db_column="action_corrective")
    corrige = models.BooleanField(default=False, db_column="corrige")
    corrige_at = models.DateTimeField(blank=True, null=True, db_column="corrige_at")
    created_at = models.DateTimeField(auto_now_add=True, db_column="created_at")
    updated_at = models.DateTimeField(auto_now=True, db_column="updated_at")

    class Meta:
        managed = False
        db_table = "controle_reponse"
        unique_together = (("fiche_id", "controle_id"),)