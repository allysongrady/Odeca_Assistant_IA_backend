from django.db import models
class vision_institution(models.Model):
    description = models.CharField(max_length=255, null=False, db_column='description')
    code = models.CharField(max_length=255, null=True, blank=True, db_column='code')


    class Meta:
        # managed=False
        db_table = '"vision"."vision_institution"'
        
    def __str__(self):
        return self.description
    

