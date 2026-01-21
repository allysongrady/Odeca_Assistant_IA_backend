from django.db import models
from vison_app.modules.vision_institution.models import vision_institution

class vision_pilier(models.Model):
    id = models.SmallAutoField(
        primary_key=True,
        db_column="id"
    )
    
    description = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column="description"
    )
    
    id_institution = models.ForeignKey(
        vision_institution,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_institution"
    )
    
    code = models.CharField(
        max_length=10,
        null=True,
        blank=True,
        db_column="code"
    )

    class Meta:
        db_table = '"vision"."vision_pilier"'

    def __str__(self):
        return self.description if self.description else ""
