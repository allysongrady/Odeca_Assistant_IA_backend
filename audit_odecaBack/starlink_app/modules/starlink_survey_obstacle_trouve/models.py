from django.db import models

class starlink_survey_obstacle_trouve(models.Model):
    obtacle_trouve_id = models.BigAutoField(
        primary_key=True,
        db_column='obtacle_trouve_id'
    )
    descr_obtacle_trouve = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='descr_obtacle_trouve'
    )

    class Meta:
        db_table = 'starlink_survey_obstacle_trouve'
        managed = False 

    def __str__(self):
        return f"{self.obtacle_trouve_id} - {self.descr_obtacle_trouve}"
