from django.db import models
from station_app.modules.station_devise.models import station_devise

class syst_societe_config_monnaie(models.Model):
    id=models.BigAutoField(primary_key=True) 
    code_societe=models.CharField(max_length=100,null=True)
    devise_id = models.ForeignKey(station_devise, on_delete=models.SET_NULL, null=True, db_column='devise_id')
     
    class Meta:
        db_table = 'syst_societe_config_monnaie'
        
    def __str__(self):
        return self.code_societe