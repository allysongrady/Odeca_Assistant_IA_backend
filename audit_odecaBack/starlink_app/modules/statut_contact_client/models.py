# models.py
from django.db import models

class StatutContactClient(models.Model):
    ID_STATUT_CONTACT = models.AutoField(primary_key=True, db_column='ID_STATUT_CONTACT')
    DESC_STATUT_CONTACT = models.CharField(max_length=100, db_column='DESC_STATUT_CONTACT')
    
    class Meta:
        db_table = 'statut_contact_client'
    
    def __str__(self):
        return self.DESC_STATUT_CONTACT