from django.db import models
from vison_app.modules.vision_objectif.models import vision_objectif

class vision_objectif_indicateur_effet(models.Model):
    ID_OBJECTIF = models.ForeignKey(
        vision_objectif,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="ID_OBJECTIF"
    )


    DESCRIPTION = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column="DESCRIPTION"
    )


    class Meta:
        db_table = '"vision"."vision_objectif_indicateur_effet"'


    def __str__(self):
        return self.DESCRIPTION
