from nyakiriza_app.modules.commune.models import Commune
from django.db import models


class Site(models.Model):
    site_id = models.BigAutoField(
        primary_key=True, db_column="site_id"
    )
    commune_id = models.ForeignKey(
        Commune,
        on_delete=models.RESTRICT,
        db_column="commune_id",
        related_name="sites",
    )
    code_odk = models.CharField(
        max_length=230, unique=True, db_column="code_odk"
    )
    nom = models.CharField(max_length=250, db_column="nom")
    type_site = models.CharField(
        max_length=30, db_column="type_site"
    )  # Correspond à l'ENUM type_site_code en base
    latitude_ref = models.DecimalField(
        max_digits=9, decimal_places=6, null=True, blank=True, db_column="latitude_ref"
    )
    longitude_ref = models.DecimalField(
        max_digits=9, decimal_places=6, null=True, blank=True, db_column="longitude_ref"
    )
    actif = models.BooleanField(default=True, db_column="actif")
    created_at = models.DateTimeField(
        auto_now_add=True, db_column="created_at"
    )
    updated_at = models.DateTimeField(auto_now=True, db_column="updated_at")

    class Meta:
        managed = False
        db_table = "site"