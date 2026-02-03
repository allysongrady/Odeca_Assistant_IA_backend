from django.db import models

class starlink_survey_travaux_requis(models.Model):
    travail_requis_id = models.BigAutoField(
        primary_key=True,
        db_column='travail_requis_id'
    )
    travail_requis = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='travail_requis'
    )

    class Meta:
        db_table = 'starlink_survey_travaux_requis'
        managed = False 

    def __str__(self):
        return f"{self.travail_requis_id} - {self.travail_requis}"
