# models.py
from django.db import models

class TypeClient(models.Model):
    # Avec AutoField, Django gère automatiquement l'auto-incrémentation
    ID_TYPE_CLIENT = models.AutoField(primary_key=True, db_column='ID_TYPE_CLIENT')
    DESC_TYPE_CLIENT = models.CharField(max_length=100, db_column='DESC_TYPE_CLIENT')
    
    class Meta:
        db_table = 'type_client' 
        # managed = True par défaut
    
    def __str__(self):
        return self.DESC_TYPE_CLIENT