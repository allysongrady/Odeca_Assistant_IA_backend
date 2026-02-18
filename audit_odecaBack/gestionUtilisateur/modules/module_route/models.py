from django.db import models
from gestionUtilisateur.modules.module.models import module
class module_route(models.Model):
    module_route_id=models.AutoField(primary_key=True,db_column="module_route_id")
    path = models.CharField(max_length=255, null=True, db_column="path")
    module_id = models.ForeignKey(module, null=True, on_delete=models.CASCADE, db_column='module_id')
    nom_route = models.CharField(max_length=255, null=True, db_column="nom_route")
    collect = models.BooleanField(db_column="collect",default=False)
    niveau = models.SmallIntegerField(db_column="niveau", null=True, blank=True)
   
    class Meta:    
        db_table = 'module_route'
    def __str__(self):
        return self.nom_route

	