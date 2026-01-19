from django.db import models
from vison_app.modules.vision_institution.models import vision_institution

class vision_pilier(models.Model):
    ID_INSTITUTION = models.ForeignKey(
        vision_institution,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="ID_INSTITUTION"
    )


    DESCRIPTION = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )


    class Meta:
        db_table = '"vision"."vision_pilier"'


    def __str__(self):
        return self.DESCRIPTION
