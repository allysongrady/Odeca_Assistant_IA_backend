from django.db import models
from ..starlink_type_kit.models import StarlinkTypeKit

class starlink_kit_contenu_box(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.CharField(
        max_length=100,
        null=False,
        blank=False
    )
    type_kit_id = models.ForeignKey(
        StarlinkTypeKit,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="type_kit_id"
    )

    class Meta:
        db_table = "starlink_kit_contenu_box"
