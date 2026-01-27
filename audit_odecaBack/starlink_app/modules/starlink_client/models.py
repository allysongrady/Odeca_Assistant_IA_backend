from django.db import models
from ..starlink_type_client.models import StarlinkTypeClient

class StarlinkClient(models.Model):
    id = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=255, null=True, blank=True)
    type_client = models.ForeignKey(
        StarlinkTypeClient, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True,
        db_column='type_client'
    )
    telephone = models.CharField(max_length=255, null=True, blank=True)
    email = models.EmailField(max_length=255, null=True, blank=True,db_column="email")
    code = models.CharField(max_length=100, null=True, blank=True)
    
    class Meta:
        db_table = 'starlink_client'
        managed = False  # Django ne gère pas la table (elle existe déjà)
    
    def __str__(self):
        return self.nom or f"Client {self.id}"