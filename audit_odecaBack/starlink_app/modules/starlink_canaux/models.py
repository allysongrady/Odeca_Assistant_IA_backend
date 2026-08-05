from django.db import models
from ..starlink_type_canal.models import starlink_type_canal

class StarlinkCanaux(models.Model):
    id = models.BigAutoField(primary_key=True)
    description = models.CharField(max_length=255, null=True, blank=True)
    type_canal_id=models.ForeignKey(starlink_type_canal, on_delete=models.SET_NULL, null=True, blank=True, db_column='type_canal_id')
    
    class Meta:
        db_table = 'starlink_canaux'
        managed = False  # Django ne gère pas la table (elle existe déjà)
    
    def __str__(self):
        return self.description or f"Canal {self.id}"