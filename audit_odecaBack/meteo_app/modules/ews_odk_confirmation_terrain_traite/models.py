# models.py
from django.db import models
from meteo_app.modules.ews_odk_confirmation_terrain.models import OdkConfirmationJson

class OdkConfirmationTerrainTraite(models.Model):
    id = models.BigAutoField(primary_key=True)

    id_json = models.ForeignKey(
        OdkConfirmationJson,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        db_column="id_json",
        related_name="traitements",
    )

    code_declaration = models.CharField(max_length=50)  # NOT NULL
    constat = models.SmallIntegerField()  # NOT NULL  (Postgres: SMALLINT)
    matricule = models.CharField(max_length=50)  # NOT NULL

    latitude = models.FloatField(null=True, blank=True)   # DOUBLE PRECISION
    longitude = models.FloatField(null=True, blank=True)  # DOUBLE PRECISION

    image = models.TextField(null=True, blank=True)  # TEXT NULL
    observations = models.TextField()  # NOT NULL

    deviceid = models.TextField(null=True, blank=True)  # TEXT NULL
    date_insertion = models.DateTimeField(auto_now_add=True)  # DEFAULT NOW()

    class Meta:
        # -> "meteo"."odk_confirmation_terrain_traite"
        db_table = 'meteo"."odk_confirmation_terrain_traite'
        indexes = [
            models.Index(fields=["code_declaration"], name="idx_odk_confirm_code"),
            models.Index(fields=["date_insertion"], name="idx_odk_confirm_created"),
        ]

    def __str__(self):
        return f"ODK traite #{self.id} code={self.code_declaration} constat={self.constat}"
