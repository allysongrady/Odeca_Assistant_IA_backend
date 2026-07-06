# models.py
from django.db import models

class logistique_chauffeur(models.Model):
    chauffeur_id = models.AutoField(primary_key=True, db_column='chauffeur_id')
    nom = models.CharField(max_length=100, db_column='nom')
    telephone = models.CharField(max_length=30, null=True, blank=True, db_column='telephone')
    email = models.CharField(max_length=100, null=True, blank=True, db_column='email')
    adresse = models.CharField(max_length=100, null=True, blank=True, db_column='adresse')
    numero_permis = models.CharField(max_length=50, null=True, blank=True, db_column='numero_permis')
    categorie_permis = models.CharField(max_length=20, null=True, blank=True, db_column='categorie_permis')
    actif = models.BooleanField(default=True, null=True, blank=True, db_column='actif')
    created_at = models.DateTimeField(auto_now_add=True, db_column='created_at')

    class Meta:
        db_table = 'logistique_chauffeur'

    def __str__(self):
        return f"{self.nom}"