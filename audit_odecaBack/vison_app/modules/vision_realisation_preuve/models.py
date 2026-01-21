from django.db import models
from vison_app.modules.vision_realisation.models import vision_realisation as VisionRealisation

class vision_realisation_preuve(models.Model):
    id = models.BigAutoField(
        primary_key=True,
        db_column="id"
    )

    realisation_id = models.ForeignKey(
        VisionRealisation,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="realisation_id"
    )

    path = models.FileField(
        max_length=255,
        null=True,
        blank=True,
        upload_to="visions/preuves/",
        db_column="path"
    )

    description = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column="description"
    )

    class Meta:
        db_table = '"vision"."vision_realisation_preuve"'

    def __str__(self):
        return f"Evidence {self.id} for Realisation {self.realisation_id}"