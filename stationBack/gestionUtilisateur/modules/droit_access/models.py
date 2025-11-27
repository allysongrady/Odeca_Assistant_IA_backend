from django.db import models
from gestionUtilisateur.modules.module_.models import module
from gestionUtilisateur.modules.module_route.models import module_route
from gestionUtilisateur.modules.admin_profil_user.models import admin_profil_user
from localisation_app.modules.syst_fonction.models import SystFonction
class droit_access(models.Model):
    DROIT_ID=models.BigAutoField(primary_key=True,db_column='DROIT_ID')
    MODULE_ID=models.ForeignKey(module,null=True,on_delete=models.SET_NULL,db_column='MODULE_ID')
    MODULE_ROUTE_ID=models.ForeignKey(module_route,null=False,on_delete=models.CASCADE,db_column='MODULE_ROUTE_ID')
    PROFIL_ID=models.ForeignKey(admin_profil_user,null=False,on_delete=models.CASCADE,db_column='PROFIL_ID')
    NIVEAU_MENU=models.IntegerField(null=True,db_column="NIVEAU_MENU")
    CREATE_FLAG = models.BooleanField(default=False, db_column='CREATE_FLAG')
    UPDATE_FLAG = models.BooleanField(default=False, db_column='UPDATE_FLAG')
    DELETE_FLAG = models.BooleanField(default=False, db_column='DELETE_FLAG')
    POSTE_ID = models.ForeignKey(SystFonction, null=True,on_delete=models.CASCADE, db_column='POSTE_ID')
    class Meta:
        db_table = 'droit_acces'
        
    def __str__(self):
        return str(self.DROIT_ID)