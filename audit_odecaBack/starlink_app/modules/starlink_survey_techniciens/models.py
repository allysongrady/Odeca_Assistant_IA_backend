from django.db import models
from gestionUtilisateur.models import admin_user
from starlink_app.modules.starlink_survey.models import starlink_survey


class starlink_survey_techniciens(models.Model):
    survey_technicien_id = models.AutoField(primary_key=True)
    survey_id = models.ForeignKey(starlink_survey, on_delete=models.CASCADE, blank=True, null=True, db_column='survey_id')
    # id_technicien= models.IntegerField(null=True, blank=True, db_column='id_technicien')
    id_technicien= models.ForeignKey(admin_user, on_delete=models.SET_NULL, null=True, blank=True, db_column='id_technicien')
    autre_technicien= models.CharField(max_length=100, null=True, blank=True, db_column='autre_technicien')
    signature=models.FileField(upload_to='signatures/', null=True, blank=True, db_column='signature')
    
    class Meta:
        db_table = 'starlink_survey_techniciens'
        ordering = ['-survey_technicien_id']

    def __str__(self):
        return f"Survey Technicien {self.survey_technicien_id}"