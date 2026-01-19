from django.db import models
from vison_app.modules.vision_objectif_indicateur_effet.models import vision_objectif_indicateur_effet

class vision_indicateur_cible(models.Model):
    ID_INDICATEUR_EFFET = models.ForeignKey(
        vision_objectif_indicateur_effet,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="ID_INDICATEUR_EFFET"
    )


    DESCRIPTION = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )


    class Meta:
        db_table = '"vision"."vision_indicateur_cible"'


    def __str__(self):
        return self.DESCRIPTION
