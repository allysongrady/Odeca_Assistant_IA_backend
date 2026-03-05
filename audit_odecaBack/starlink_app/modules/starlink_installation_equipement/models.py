from django.db import models


class StarlinkInstallationEquipement(models.Model):
    id_equipement = models.AutoField(
        primary_key=True,
        db_column="id_equipement"
    )
    desc_equipement = models.CharField(
        max_length=200,
        null=True,
        blank=True,
        db_column="desc_equipement"
    )

    class Meta:
        db_table = "starlink_installation_equipement"
        managed = True

    def __str__(self):
        return (
            f"{self.desc_equipement}"
            if self.desc_equipement
            else f"Equipement {self.id_equipement}"
        )