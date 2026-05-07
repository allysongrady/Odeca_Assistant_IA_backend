from django.db import models


class starlink_installation_raison_migration(models.Model):
    raison_migration_id = models.IntegerField(
        primary_key=True,
        db_column='raison_migration_id'
    )
    description = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        db_column='description'
    )

    class Meta:
        db_table = 'starlink_installation_raison_migration'
        managed = True

    def __str__(self):
        return f"{self.description}" if self.description else f"Échéance {self.raison_migration_id}"