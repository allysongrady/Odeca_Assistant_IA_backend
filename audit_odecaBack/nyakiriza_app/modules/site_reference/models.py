from django.db import models
from nyakiriza_app.modules.sites_nyakiriza.models import Site


class SiteReference(models.Model):
    site_reference_id = models.BigAutoField(
        primary_key=True, db_column="site_reference_id"
    )
    site_id = models.ForeignKey(
        Site,
        on_delete=models.RESTRICT,
        db_column="site_id",
        related_name="references",
    )
    code_odk = models.CharField(
        max_length=250, unique=True, db_column="code_odk"
    )
    nom_reference = models.CharField(
        max_length=250, db_column="nom_reference"
    )
    phase = models.CharField(
        max_length=50, blank=True, null=True, db_column="phase"
    )
    entreprise = models.CharField(
        max_length=120, blank=True, null=True, db_column="entreprise"
    )
    lot = models.CharField(
        max_length=30, blank=True, null=True, db_column="lot"
    )
    option_reference = models.CharField(
        max_length=30, blank=True, null=True, db_column="option_reference"
    )
    actif = models.BooleanField(default=True, db_column="actif")
    created_at = models.DateTimeField(
        auto_now_add=True, db_column="created_at"
    )
    updated_at = models.DateTimeField(auto_now=True, db_column="updated_at")

    class Meta:
        managed = False
        db_table = "site_reference"