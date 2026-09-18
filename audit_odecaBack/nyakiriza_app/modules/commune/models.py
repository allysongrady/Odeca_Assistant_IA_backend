from django.db import models
from nyakiriza_app.modules.district.models import District


class Commune(models.Model):
    commune_id = models.BigAutoField(
        primary_key=True, db_column="commune_id"
    )
    district_id = models.ForeignKey(
        District,
        on_delete=models.RESTRICT,
        db_column="district_id",
        related_name="communes",
    )
    code_odk = models.CharField(
        max_length=190, unique=True, db_column="code_odk"
    )
    nom = models.CharField(max_length=180, db_column="nom")
    actif = models.BooleanField(default=True, db_column="actif")
    created_at = models.DateTimeField(
        auto_now_add=True, db_column="created_at"
    )
    updated_at = models.DateTimeField(auto_now=True, db_column="updated_at")

    class Meta:
        managed = False
        db_table = "commune"