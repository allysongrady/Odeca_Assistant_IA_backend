from django.db import models
class vision_institution(models.Model):
    description = models.CharField(max_length=255, null=False, db_column='description')
    code = models.FileField(upload_to='excel/', db_column='code', null=True, blank=True)


    class Meta:
        # managed=False
        db_table = '"vision"."vision_institution"'
        
    def __str__(self):
        return self.description
    

