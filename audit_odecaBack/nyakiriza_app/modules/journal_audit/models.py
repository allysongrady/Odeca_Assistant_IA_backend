from django.db import models
from nyakiriza_app.modules.fiche_acceptation.models import FicheAcceptation

class JournalAudit(models.Model):
    audit_id = models.BigAutoField(primary_key=True, db_column="audit_id")
    fiche_id = models.ForeignKey(
        FicheAcceptation,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        db_column="fiche_id",
        related_name="audits"
    )
    entite = models.CharField(max_length=100, db_column="entite")
    entite_id = models.CharField(max_length=100, db_column="entite_id")
    action = models.CharField(max_length=30, db_column="action")
    ancienne_valeur = models.JSONField(blank=True, null=True, db_column="ancienne_valeur")
    nouvelle_valeur = models.JSONField(blank=True, null=True, db_column="nouvelle_valeur")
    auteur = models.CharField(max_length=180, blank=True, null=True, db_column="auteur")
    appareil = models.CharField(max_length=255, blank=True, null=True, db_column="appareil")
    adresse_ip = models.GenericIPAddressField(blank=True, null=True, db_column="adresse_ip")
    effectue_at = models.DateTimeField(auto_now_add=True, db_column="effectue_at")

    class Meta:
        managed = False
        db_table = "journal_audit"