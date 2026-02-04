from django.db import models

class starlink_survey_technologie_utilise(models.Model):
    technologie_id = models.BigAutoField(
        primary_key=True,
        db_column='technologie_id'
    )
    description = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='description'
    )

    class Meta:
        db_table = 'starlink_survey_technologie_utilise'
        managed = False 

    def __str__(self):
        return f"{self.technologie_id} - {self.description}"
