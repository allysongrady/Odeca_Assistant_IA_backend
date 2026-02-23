from django.db import models


class StarlinkAutreFrais(models.Model):
    autre_frais_id = models.AutoField(
        primary_key=True,
        db_column='autre_frais_id'
    )
    description = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        db_column='description'
    )

    class Meta:
        db_table = 'starlink_autre_frais'
        managed = True

    def __str__(self):
        return f"{self.description}" if self.description else f"Autre frais {self.autre_frais_id}"