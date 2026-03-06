from django.db import models
from starlink_app.modules.starlink_survey.models import starlink_survey
from starlink_app.modules.starlink_installation.models import starlink_installation
# from starlink_app.modules.starlink_installation_validation.models import starlink_installation_validation


class starlink_installation_validation_kit(models.Model):
    id_validation_starlink_kit = models.AutoField(primary_key=True)
    installation_starlink_id = models.ForeignKey(starlink_installation, on_delete=models.CASCADE, blank=True, null=True, db_column='installation_starlink_id')
    # id_validation = models.ForeignKey(starlink_installation_validation, on_delete=models.CASCADE, blank=True, null=True, db_column='id_validation')
    id_validation= models.IntegerField(null=True, blank=True, db_column='id_validation')
 
    class Meta:
        db_table = 'starlink_installation_validation_kit'
        ordering = ['-id_validation_starlink_kit']

    def __str__(self):
        return f"validation kit {self.id_validation_starlink_kit}"