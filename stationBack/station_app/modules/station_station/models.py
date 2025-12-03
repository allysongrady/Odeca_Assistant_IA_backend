from django.db import models
class station_station(models.Model):
    code_societe=models.CharField(max_length=100,null=True,db_column='code_societe')
    description=models.CharField(max_length=100,null=True,db_column='description')
    code=models.CharField(max_length=100,null=True,db_column='code')
    lat=models.CharField(max_length=100,null=True,db_column='lat')
    lon=models.CharField(max_length=100,null=True,db_column='lon')
    statut=models.SmallIntegerField(null=True,db_column='statut')
    date_insertion=models.DateTimeField(auto_now_add=True,db_column='date_insertion')
    class Meta:
        # managed:False
        db_table = 'station_station'
    def __str__(self):
        return self.description 

