from django.db import models
class vision_institution(models.Model):
    DESCRIPTION=models.CharField(max_length=255,null=False,db_column='DESCRIPTION')
    test= models.FileField(upload_to='excel/', db_column='test', null=True, blank=True)


    class Meta:
        # managed=False
        db_table = '"vision"."vision_institution"'
        
    def __str__(self):
        return self.DESCRIPTION
    

