from django.db import models
from station_app.modules.commercial_vente.models import commercial_vente
from station_app.modules.commercial_catalogue_produit.models import commercial_catalogue_produit

class commercial_vente_dette(models.Model):
    id = models.BigAutoField(primary_key=True)
    vente_id = models.ForeignKey(commercial_vente, on_delete=models.CASCADE, null=True, db_column='vente_id')
    
    nom_complet=models.CharField(max_length=255,null=True,db_column="nom_complet")
    telephone=models.CharField(max_length=255,null=True,db_column="telephone")
  
    class Meta:
        db_table = "commercial_vente_dette"
