from django.db import models
from vison_app.modules.vision_pilier.models import vision_pilier

class vision_objectif(models.Model):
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
    
    id_pilier = models.ForeignKey(
        vision_pilier,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_pilier"
    )
    
    code = models.CharField(
        max_length=10,
        null=True,
        blank=True,
        db_column="code"
    )

    class Meta:
        db_table = '"vision"."vision_objectif"'

    def __str__(self):
        return self.description if self.description else ""
