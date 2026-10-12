from django.db import models
from nyakiriza_app.modules.province.models import Province
 

class District(models.Model):
    district_id = models.BigAutoField(
        primary_key=True, db_column="district_id"
    )
    province_id = models.ForeignKey(
        Province,
        on_delete=models.RESTRICT,
        db_column="province_id",
        related_name="districts",
    )
    code_odk = models.CharField(
        max_length=160, unique=True, db_column="code_odk"
    )
    nom = models.CharField(max_length=180, db_column="nom")
    type_district = models.CharField(
        max_length=30, blank=True, null=True, db_column="type_district"
    )
    actif = models.BooleanField(default=True, db_column="actif")
    created_at = models.DateTimeField(
        auto_now_add=True, db_column="created_at"
    )
    updated_at = models.DateTimeField(auto_now=True, db_column="updated_at")

    class Meta:
        managed = False
        db_table = "district"