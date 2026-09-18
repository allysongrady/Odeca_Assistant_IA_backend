from django.db import models


class Installateur(models.Model):
    installateur_id = models.BigAutoField(
        primary_key=True, db_column="installateur_id"
    )
    code_odk = models.CharField(
        max_length=100, unique=True, blank=True, null=True, db_column="code_odk"
    )
    nom_complet = models.CharField(
        max_length=180, db_column="nom_complet"
    )
    entreprise = models.CharField(
        max_length=180, blank=True, null=True, db_column="entreprise"
    )
    telephone = models.CharField(
        max_length=30, blank=True, null=True, db_column="telephone"
    )
    email = models.EmailField(
        max_length=254, blank=True, null=True, db_column="email"
    )
    est_option_autre = models.BooleanField(
        default=False, db_column="est_option_autre"
    )
    actif = models.BooleanField(default=True, db_column="actif")
    created_at = models.DateTimeField(
        auto_now_add=True, db_column="created_at"
    )
    updated_at = models.DateTimeField(auto_now=True, db_column="updated_at")

    class Meta:
        managed = False
        db_table = "installateur"