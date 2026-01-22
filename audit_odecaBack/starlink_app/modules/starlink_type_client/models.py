from django.db import models

class StarlinkTypeClient(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=255, null=True, blank=True)
    
    class Meta:
        db_table = 'starlink_type_client'
        managed = False  # Django ne gère pas la table (elle existe déjà)
    
    def __str__(self):
        return self.description or f"Type Client {self.id}"