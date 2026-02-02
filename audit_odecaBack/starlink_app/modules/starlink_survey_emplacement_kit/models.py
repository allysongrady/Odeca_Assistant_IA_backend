from django.db import models

class starlink_survey_emplacement_kit(models.Model):
    emplacement_id = models.BigAutoField(
        primary_key=True,
        db_column='emplacement_id'
    )
    emplacement = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='emplacement'
    )

    class Meta:
        db_table = 'starlink_survey_emplacement_kit'
        managed = False 

    def __str__(self):
        return f"{self.emplacement_id} - {self.emplacement}"
