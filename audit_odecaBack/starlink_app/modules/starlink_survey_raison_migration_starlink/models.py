from django.db import models

class starlink_survey_raison_migration_starlink(models.Model):
    migre_starlink_id = models.BigAutoField(
        primary_key=True,
        db_column='migre_starlink_id'
    )
    descr_migre_starlink = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='descr_migre_starlink'
    )

    class Meta:
        db_table = 'starlink_survey_raison_migration_starlink'
        managed = False 

    def __str__(self):
        return f"{self.migre_starlink_id} - {self.descr_migre_starlink}"
