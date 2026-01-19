from django.db import models
class vision_institution(models.Model):
    DESCRIPTION=models.CharField(max_length=100,null=False,db_column='DESCRIPTION')


    class Meta:
        # managed=False
        db_table = '"vision"."vision_institution"'
        
    def __str__(self):
        return self.DESCRIPTION
    

