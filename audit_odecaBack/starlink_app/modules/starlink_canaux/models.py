from django.db import models

class StarlinkCanaux(models.Model):
    id = models.BigAutoField(primary_key=True)
    description = models.CharField(max_length=255, null=True, blank=True)
    
    class Meta:
        db_table = 'starlink_canaux'
        managed = False  # Django ne gère pas la table (elle existe déjà)
    
    def __str__(self):
        return self.description or f"Canal {self.id}"