from django.db import models
from gestionUtilisateur.models import admin_user
from starlink_app.modules.starlink_installation.models import starlink_installation



class starlink_installation_technicien(models.Model):
    id_installation_technicien = models.AutoField(primary_key=True)
    installation_id = models.ForeignKey(starlink_installation, on_delete=models.CASCADE, blank=True, null=True, db_column='installation_id')
    id_technicien = models.ForeignKey(admin_user, on_delete=models.CASCADE, blank=True, null=True, db_column='id_technicien')
    # id_technicien= models.IntegerField(null=True, blank=True, db_column='id_technicien')
    autre_technicien= models.CharField(max_length=100, null=True, blank=True, db_column='autre_technicien')
    path_signature_technicien=models.FileField(upload_to='signatures/', null=True, blank=True, db_column='path_signature_technicien')
    
    class Meta:
        db_table = 'starlink_installation_technicien'
        ordering = ['-id_installation_technicien']

    def __str__(self):
        return f"Installation Technicien {self.id_installation_technicien}"