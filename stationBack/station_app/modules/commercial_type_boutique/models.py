from django.db import models
class commercial_type_boutique(models.Model):
    description=models.CharField(max_length=255,null=True,db_column='description')

    class Meta:
        # managed:False
        db_table = 'commercial_type_boutique'
    def __str__(self):
        return self.description 

