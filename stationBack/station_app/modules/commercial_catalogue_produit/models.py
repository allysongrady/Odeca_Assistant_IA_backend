from django.db import models
from station_app.modules.commercial_produit_categorie.models import commercial_produit_categorie
from station_app.modules.commercial_produit_sous_categorie.models import commercial_produit_sous_categorie
from station_app.modules.commercial_produit_unite_vente.models import commercial_produit_unite_vente

class commercial_catalogue_produit(models.Model):
    unite_vente_id = models.ForeignKey(commercial_produit_unite_vente, on_delete=models.CASCADE, null=True, db_column='unite_vente_id')
    categorie_id = models.ForeignKey(commercial_produit_categorie, on_delete=models.CASCADE, null=True, db_column='categorie_id')
    sous_categorie_id = models.ForeignKey(commercial_produit_sous_categorie, on_delete=models.CASCADE, null=True, db_column='sous_categorie_id')
    produit=models.CharField(max_length=255, null=True,db_column="produit")
    code_barres=models.CharField(max_length=255, null=True,db_column="code_barres")
    description=models.CharField(max_length=255, null=True,db_column="description")
    is_perissable=models.CharField(max_length=10, null=True,db_column="is_perissable")
    code_societe=models.CharField(max_length=100, null=True,db_column="code_societe")
    quantite_seuil=models.FloatField(null=True,db_column="quantite_seuil")

    class Meta:
        db_table = "commercial_catalogue_produit"
