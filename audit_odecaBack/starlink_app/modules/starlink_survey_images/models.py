from django.db import models
from starlink_app.modules.starlink_survey.models import starlink_survey


class starlink_survey_images(models.Model):
    survey_image_id = models.AutoField(primary_key=True)
    survey_id = models.ForeignKey(starlink_survey, on_delete=models.CASCADE, blank=True, null=True, db_column='survey_id')
    photo_site=models.ImageField(upload_to='survey_images/', null=True, blank=True, db_column='photo_site')
    class Meta:
        db_table = 'starlink_survey_images'
        ordering = ['-survey_image_id']

    def __str__(self):
        return f"Survey Image {self.survey_image_id}"