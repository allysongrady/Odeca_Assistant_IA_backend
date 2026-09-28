from django.db import models
from nyakiriza_app.modules.fiche_acceptation.models import FicheAcceptation
from nyakiriza_app.modules.signature_catalogue.models import SignatureCatalogue

class SignatureAcceptation(models.Model):
    signature_id = models.BigAutoField(primary_key=True, db_column="signature_id")
    fiche_id = models.ForeignKey(
        FicheAcceptation,
        on_delete=models.CASCADE,
        db_column="fiche_id",
        related_name="signatures"
    )
    signature_type_id = models.ForeignKey(
        SignatureCatalogue,
        on_delete=models.RESTRICT,
        db_column="signature_type_id",
        related_name="signatures_acceptation"
    )
    uri_fichier = models.FileField(
        upload_to='signature_acceptation/', blank=True, db_column="uri_fichier"
    )
    empreinte_sha256 = models.CharField(max_length=64, blank=True, null=True, db_column="empreinte_sha256")
    signe_par = models.CharField(max_length=180, db_column="signe_par")
    signe_at = models.DateTimeField(db_column="signe_at")
    created_at = models.DateTimeField(auto_now_add=True, db_column="created_at")

    class Meta:
        managed = False
        db_table = "signature_acceptation"
