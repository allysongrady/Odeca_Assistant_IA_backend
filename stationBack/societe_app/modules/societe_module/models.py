from django.db import models
from gestionUtilisateur.modules.module_.models import module

class societe_module(models.Model):
    id=models.AutoField(primary_key=True)
    code_societe=models.CharField(max_length=100,null=True,db_column="code_societe")
    module_id = models.ForeignKey(module, null=True, on_delete=models.SET_NULL,db_column="module_id")
   
    class Meta:    
        db_table = 'societe_module'
    def __str__(self):
        return self.code_societe

	