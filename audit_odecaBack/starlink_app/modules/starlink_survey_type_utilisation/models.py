from django.db import models

class starlink_survey_type_utilisation(models.Model):
    id_utilisation = models.BigAutoField(
        primary_key=True,
        db_column='id_utilisation'
    )
    desc_utilisation = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='desc_utilisation'
    )

    class Meta:
        db_table = 'starlink_survey_type_utilisation'
        managed = False 

    def __str__(self):
        return f"{self.id_utilisation} - {self.desc_utilisation}"
