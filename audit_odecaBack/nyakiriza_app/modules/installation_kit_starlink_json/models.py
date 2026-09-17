# models.py
from django.db import models

class InsattationKitStarlinkJson(models.Model):
    id_json = models.AutoField(primary_key=True, db_column='id_json')
    data_json = models.CharField(max_length=100, db_column='data_json')
    date_insertion = models.DateTimeField(auto_now_add=True, db_column='date_insertion')
    traite = models.SmallIntegerField(default=0, db_column='traite')

    class Meta:
        db_table = 'installation_kit_starlink_json'
    
    def __str__(self):
        return self.data_json 