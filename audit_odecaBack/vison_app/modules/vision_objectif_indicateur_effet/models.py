from django.db import models
from vison_app.modules.vision_objectif.models import vision_objectif

class vision_objectif_indicateur_effet(models.Model):
    id = models.AutoField(
        primary_key=True,
        db_column="id"
    )
    
    description = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column="description"
    )
    
    id_objectif = models.ForeignKey(
        vision_objectif,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_objectif"
    )
    
    code = models.CharField(
        max_length=10,
        null=True,
        blank=True,
        db_column="code"
    )

    class Meta:
        db_table = '"vision"."vision_objectif_indicateur_effet"'

    def __str__(self):
        return self.description if self.description else ""
