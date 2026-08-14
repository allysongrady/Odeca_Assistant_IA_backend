from django.db import models

class starlink_type_canal(models.Model):
    id = models.BigAutoField(primary_key=True)
    description = models.CharField(max_length=100, null=True, blank=True)
    
    class Meta:
        db_table = 'starlink_type_canal'
        managed = False  # Django ne gère pas la table (elle existe déjà)
    
    def __str__(self):
        return self.description or f"Type Canal {self.id}"