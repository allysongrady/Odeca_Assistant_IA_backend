from django.db import models

class vision_variable_cible(models.Model):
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

    class Meta:
        db_table = '"vision"."vision_variable_cible"'

    def __str__(self):
        return self.description if self.description else ""
