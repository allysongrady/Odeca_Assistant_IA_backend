from django.db import models
from nyakiriza_app.modules.fiche_acceptation.models import FicheAcceptation

class SynchronisationOdk(models.Model):
    synchronisation_id = models.BigAutoField(primary_key=True, db_column="synchronisation_id")
    fiche_id = models.ForeignKey(
        FicheAcceptation,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        db_column="fiche_id",
        related_name="synchronisations"
    )
    instance_id_odk = models.CharField(max_length=255, unique=True, db_column="instance_id_odk")
    submission_id = models.CharField(max_length=255, blank=True, null=True, db_column="submission_id")
    formulaire_id = models.CharField(max_length=180, db_column="formulaire_id")
    version_formulaire = models.CharField(max_length=30, db_column="version_formulaire")
    donnees_brutes = models.JSONField(db_column="donnees_brutes")
    recu_at = models.DateTimeField(auto_now_add=True, db_column="recu_at")
    traite_at = models.DateTimeField(blank=True, null=True, db_column="traite_at")
    erreur_traitement = models.TextField(blank=True, null=True, db_column="erreur_traitement")

    class Meta:
        managed = False
        db_table = "synchronisation_odk"