from django.db import models


class StarlinkEcheance(models.Model):
    id = models.SmallAutoField(
        primary_key=True,
        db_column='id'
    )
    description = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='description'
    )

    class Meta:
        db_table = 'starlink_echeance'
        managed = True

    def __str__(self):
        return f"{self.description}" if self.description else f"Échéance {self.id}"