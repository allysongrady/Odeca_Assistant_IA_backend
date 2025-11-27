from django.db import models
from gestionUtilisateur.modules.module_.models import module
class module_route(models.Model):
    MODULE_ROUTE_ID=models.AutoField(primary_key=True,db_column="MODULE_ROUTE_ID")
    PATH = models.CharField(max_length=255, null=True, db_column="PATH")
    MODULE_ID = models.ForeignKey(module, null=True, on_delete=models.CASCADE, db_column='MODULE_ID')
    NOM_ROUTE = models.CharField(max_length=255, null=True, db_column="NOM_ROUTE")
    COLLECT = models.BooleanField(db_column="COLLECT",default=False)
   
    class Meta:    
        db_table = 'module_route'
    def __str__(self):
        return self.NOM_ROUTE

	