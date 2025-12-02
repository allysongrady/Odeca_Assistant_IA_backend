from django.db import models
from gestionUtilisateur.modules.module_.models import module
from gestionUtilisateur.modules.module_route.models import module_route
from gestionUtilisateur.modules.admin_profil_user.models import admin_profil_user

class droit_access(models.Model):
    droit_id = models.BigAutoField(primary_key=True, db_column='droit_id')
    module_id = models.ForeignKey(module, null=True, on_delete=models.SET_NULL, db_column='module_id')
    module_route_id = models.ForeignKey(module_route, null=False, on_delete=models.CASCADE, db_column='module_route_id')
    profil_id = models.ForeignKey(admin_profil_user, null=False, on_delete=models.CASCADE, db_column='profil_id')
    niveau_menu = models.IntegerField(null=True, db_column='niveau_menu')
    create_flag = models.BooleanField(default=False, db_column='create_flag')
    update_flag = models.BooleanField(default=False, db_column='update_flag')
    delete_flag = models.BooleanField(default=False, db_column='delete_flag')

    class Meta:
        db_table = 'droit_acces'
        
    def __str__(self):
        return str(self.droit_id)
