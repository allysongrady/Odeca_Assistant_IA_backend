from django.db import models


class starlink_installation_secteur_activite(models.Model):
    id_secteur_activite = models.AutoField(
        primary_key=True,
        db_column="id_secteur_activite"
    )
    secteur_activite = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        db_column="secteur_activite"
    )

    class Meta:
        db_table = "starlink_installation_secteur_activite"
        managed = True

    def __str__(self):
        return (
            f"{self.secteur_activite}"
            if self.secteur_activite
            else f"Secteur d'activité {self.id_secteur_activite}"
        )