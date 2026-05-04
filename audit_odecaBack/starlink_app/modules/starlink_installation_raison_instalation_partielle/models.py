from django.db import models
from starlink_app.modules.starlink_installation_raisons_insta_partielle.models import starlink_installation_raisons_insta_partielle
from starlink_app.modules.starlink_installation.models import starlink_installation


class starlink_installation_raison_instalation_partielle(models.Model):
    starlink_installation_raison_insta_partielle_id = models.BigAutoField(
        primary_key=True,
        db_column='starlink_installation_raison_insta_partielle_id'
    )

    starlink_installation_id = models.ForeignKey(
        starlink_installation,
        on_delete=models.CASCADE,blank=True,
        db_column='starlink_installation_id',
        related_name='raisons_installation_partielle'
    )

    id_raison_insta_partielle = models.ForeignKey(
        starlink_installation_raisons_insta_partielle,
        on_delete=models.CASCADE,blank=True,
        db_column='id_raison_insta_partielle',
        related_name='installations_partielles'
    )

    class Meta:
        db_table = 'starlink_installation_raison_instalation_partielle'
        managed = True

    def __str__(self):
        return f"{self.starlink_installation_id} - {self.id_raison_insta_partielle}"