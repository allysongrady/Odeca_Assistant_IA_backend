from django.db import models
class station_devise(models.Model):
    id=models.AutoField(primary_key=True)
    description=models.CharField(max_length=255,null=True,db_column='description')

    class Meta:
        # managed:False
        db_table = 'station_devise'
    def __str__(self):
        return self.description 

