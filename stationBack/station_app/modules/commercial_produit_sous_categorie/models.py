from django.db import models
from gestionUtilisateur.models import admin_user
from station_app.modules.commercial_produit_categorie.models import commercial_produit_categorie

class commercial_produit_sous_categorie(models.Model):
    id = models.BigAutoField(primary_key=True)
    categorie_id = models.ForeignKey(commercial_produit_categorie, on_delete=models.CASCADE, null=True, db_column='categorie_id')
    description=models.CharField(max_length=255, null=True,db_column="description")
    code_societe=models.CharField(max_length=100,null=True,db_column='code_societe')
    class Meta:
        db_table = "commercial_produit_sous_categorie"
