from django.db import models


class Province(models.Model):
    province_id = models.BigAutoField(
        primary_key=True, db_column="province_id"
    )
    code_odk = models.CharField(
        max_length=120, unique=True, db_column="code_odk"
    )
    nom = models.CharField(
        max_length=150, unique=True, db_column="nom"
    )
    actif = models.BooleanField(default=True, db_column="actif")
    created_at = models.DateTimeField(
        auto_now_add=True, db_column="created_at"
    )
    updated_at = models.DateTimeField(auto_now=True, db_column="updated_at")

    class Meta:
        managed = False
        db_table = "province"