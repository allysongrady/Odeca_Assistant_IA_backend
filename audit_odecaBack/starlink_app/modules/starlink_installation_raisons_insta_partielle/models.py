from django.db import models


class starlink_installation_raisons_insta_partielle(models.Model):
    id_raison_insta_partielle = models.IntegerField(
        primary_key=True,
        db_column='id_raison_insta_partielle'
    )

    desc_raison = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='desc_raison'
    )

    class Meta:
        db_table = 'starlink_installation_raisons_insta_partielle'
        managed = True

    def __str__(self):
        return f"{self.desc_raison}" if self.desc_raison else f"Raison {self.id_raison_insta_partielle}"