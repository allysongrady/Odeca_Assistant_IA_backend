# models.py
from django.db import models
from meteo_app.modules.ews_odk_confirmation_terrain.models import OdkConfirmationJson

class OdkConfirmationTerrainTraite(models.Model):
    id = models.BigAutoField(primary_key=True)

    id_json = models.ForeignKey(
        OdkConfirmationJson,
        null=True, blank=True,
        on_delete=models.SET_NULL,
        db_column="id_json",
        related_name="traitements",
    )

    code_declaration = models.CharField(max_length=50)
    constat = models.SmallIntegerField()
    matricule = models.CharField(max_length=50)

    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    image = models.TextField(null=True, blank=True)

    audio_note = models.CharField(max_length=1000, null=True, blank=True)
    video_clip = models.CharField(max_length=1000, null=True, blank=True)
    image_drone = models.CharField(max_length=1000, null=True, blank=True)

    observations = models.TextField()
    deviceid = models.TextField(null=True, blank=True)
    date_insertion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "odk_confirmation_terrain_traite"
        managed = False
        indexes = [
            models.Index(fields=["code_declaration"], name="idx_odk_confirm_code"),
            models.Index(fields=["date_insertion"], name="idx_odk_confirm_created"),
        ]


# meteo_app/modules/ews_odk_confirmation_terrain_traite/models.py
# from django.db import models
# from meteo_app.modules.ews_odk_confirmation_terrain.models import OdkConfirmationJson


# class OdkConfirmationTerrainTraite(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     id_json = models.ForeignKey(
#         OdkConfirmationJson,
#         on_delete=models.SET_NULL,
#         null=True,
#         blank=True,
#         db_column="id_json"
#     )
#     code_declaration = models.CharField(max_length=50)
#     constat = models.SmallIntegerField()
#     matricule = models.CharField(max_length=50)
#     latitude = models.FloatField(null=True, blank=True)
#     longitude = models.FloatField(null=True, blank=True)
#     image = models.CharField(max_length=500, null=True, blank=True)
#     audio_note = models.CharField(max_length=500, null=True, blank=True)
#     video_clip = models.CharField(max_length=500, null=True, blank=True)
#     image_drone = models.CharField(max_length=500, null=True, blank=True)
#     observations = models.TextField()
#     deviceid = models.TextField(null=True, blank=True)
#     date_insertion = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         db_table = '"meteo"."odk_confirmation_terrain_traite"'
#         ordering = ["-date_insertion"]

#     def __str__(self):
#         return f"{self.code_declaration} - {self.date_insertion}"