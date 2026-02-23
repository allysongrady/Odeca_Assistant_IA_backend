from django.db import models


class StarlinkExtensionMateriels(models.Model):
    materiel_id = models.AutoField(
        primary_key=True,
        db_column='materiel_id'
    )
    description = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        db_column='description'
    )

    class Meta:
        db_table = 'starlink_extension_materiels'
        managed = True

    def __str__(self):
        return f"{self.description}" if self.description else f"Materiel {self.materiel_id}"