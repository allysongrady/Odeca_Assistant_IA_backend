from django.db import models
from vison_app.modules.vision_objectif_indicateur_effet.models import vision_objectif_indicateur_effet

class vision_indicateur_cible(models.Model):
    id = models.AutoField(
        primary_key=True,
        db_column="id"
    )

    id_indicateur_effet = models.ForeignKey(
        vision_objectif_indicateur_effet,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_indicateur_effet"
    )

    description = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column="description"
    )

    code = models.CharField(
        max_length=10,
        null=True,
        blank=True,
        db_column="code"
    )

    class Meta:
        db_table = '"vision"."vision_indicateur_cible"'

    def __str__(self):
        return self.description if self.description else ""
