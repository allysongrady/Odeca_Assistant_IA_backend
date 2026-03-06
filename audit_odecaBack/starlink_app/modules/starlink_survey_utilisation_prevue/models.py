from django.db import models
from starlink_app.modules.starlink_survey_type_utilisation.models import starlink_survey_type_utilisation
from starlink_app.modules.starlink_survey.models import starlink_survey


class starlink_survey_utilisation_prevue(models.Model):
    survey_utilisation_prevue_id = models.AutoField(primary_key=True)
    survey_id = models.ForeignKey(starlink_survey, on_delete=models.CASCADE, blank=True, null=True, db_column='survey_id')
    # utilisation_prevue_id= models.IntegerField(null=True, blank=True, db_column='utilisation_prevue_id')
    utilisation_prevue_id = models.ForeignKey(starlink_survey_type_utilisation, on_delete=models.CASCADE, blank=True, null=True, db_column='utilisation_prevue_id')
 
    class Meta:
        db_table = 'starlink_survey_utilisation_prevue'
        ordering = ['-survey_utilisation_prevue_id']

    def __str__(self):
        return f"Survey Utilisation Prevue {self.survey_utilisation_prevue_id}"