from django.db import models

from starlink_app.modules.starlink_installation_equipement.models import StarlinkInstallationEquipement
from starlink_app.modules.starlink_installation.models import starlink_installation


class starlink_installation_equipement_kit(models.Model):
    starlink_installation_equipement_kit_id = models.BigAutoField(
        primary_key=True,
        db_column='starlink_installation_equipement_kit_id'
    )

    installation_starlink_id = models.ForeignKey(
        starlink_installation,
        on_delete=models.CASCADE,
        db_column='installation_starlink_id',
        related_name='equipements_kit'
    )

    id_equipement = models.ForeignKey(
        StarlinkInstallationEquipement, 
        on_delete=models.CASCADE,
        db_column='id_equipement',
        related_name='kits_installation'
    )

    class Meta:
        db_table = 'starlink_installation_equipement_kit'
        managed = True

    def __str__(self):
        return f"{self.installation_starlink_id} - {self.id_equipement}"