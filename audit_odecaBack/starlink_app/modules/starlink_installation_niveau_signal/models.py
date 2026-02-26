from django.db import models


class StarlinkInstallationNiveauSignal(models.Model):
    id_niveau_signal = models.AutoField(
        primary_key=True,
        db_column="id_niveau_signal"
    )
    niveau_signal = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        db_column="niveau_signal"
    )

    class Meta:
        db_table = "starlink_installation_niveau_signal"
        managed = True

    def __str__(self):
        return (
            f"{self.niveau_signal}"
            if self.niveau_signal
            else f"Niveau signal {self.id_niveau_signal}"
        )