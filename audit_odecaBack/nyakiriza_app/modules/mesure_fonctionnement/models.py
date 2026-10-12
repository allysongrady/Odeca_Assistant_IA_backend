from django.db import models
from nyakiriza_app.modules.fiche_acceptation.models import FicheAcceptation

class MesureFonctionnement(models.Model):
    fiche_id = models.OneToOneField(
        FicheAcceptation,
        primary_key=True,
        on_delete=models.CASCADE,
        db_column="fiche_id",
        related_name="mesure_fonctionnement"
    )
    debit_descendant_mbps = models.DecimalField(max_digits=10, decimal_places=2, db_column="debit_descendant_mbps")
    debit_montant_mbps = models.DecimalField(max_digits=10, decimal_places=2, db_column="debit_montant_mbps")
    latence_ms = models.IntegerField(db_column="latence_ms")
    consommation_actuelle = models.IntegerField(db_column="consommation_actuelle")
    quota_abonnement = models.IntegerField(db_column="quota_abonnement")
    nombre_personnes_formees = models.IntegerField(db_column="nombre_personnes_formees")
    created_at = models.DateTimeField(auto_now_add=True, db_column="created_at")
    updated_at = models.DateTimeField(auto_now=True, db_column="updated_at")

    class Meta:
        managed = False
        db_table = "mesure_fonctionnement"