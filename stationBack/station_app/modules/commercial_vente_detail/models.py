from django.db import models
from station_app.modules.commercial_vente.models import commercial_vente
from station_app.modules.commercial_catalogue_produit.models import commercial_catalogue_produit

class commercial_vente_detail(models.Model):
    id = models.BigAutoField(primary_key=True)
    vente_id = models.ForeignKey(commercial_vente, on_delete=models.CASCADE, null=True, db_column='vente_id')
    produit_id = models.ForeignKey(commercial_catalogue_produit, on_delete=models.CASCADE, null=True, db_column='produit_id')

    quantite=models.FloatField(null=True,db_column="quantite")
    quantite_initiale=models.FloatField(null=True,db_column="quantite_initiale")
    quantite_finale=models.FloatField(null=True,db_column="quantite_finale")
    prix_vente=models.FloatField(null=True,db_column="prix_vente")
    class Meta:
        db_table = "commercial_vente_detail"
