from django.db import models
from vison_app.modules.vision_pilier.models import vision_pilier

class vision_objectif(models.Model):
    ID_PILIER = models.ForeignKey(
        vision_pilier,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="ID_PILIER"
    )


    DESCRIPTION = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )


    class Meta:
        db_table = '"vision"."vision_objectif"'


    def __str__(self):
        return self.DESCRIPTION
