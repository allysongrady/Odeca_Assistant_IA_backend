from django.db import models
from station_app.modules.commercial_commande_achat.models import commercial_commande_achat
from station_app.modules.commercial_catalogue_produit.models import commercial_catalogue_produit

class commercial_commande_achat_produit(models.Model):
    commande_achat_id = models.ForeignKey(commercial_commande_achat, on_delete=models.CASCADE, null=True, db_column='commande_achat_id')
    produit_id = models.ForeignKey(commercial_catalogue_produit, on_delete=models.CASCADE, null=True, db_column='produit_id')
    qte_achat=models.FloatField(null=True,db_column="qte_achat")
    pu_achat=models.FloatField(null=True,db_column="pu_achat")
    pu_achat_depense=models.FloatField(null=True,db_column="pu_achat_depense")
    pu_achat_depense_description=models.TextField(null=True,db_column="pu_achat_depense_description")


    class Meta:
        db_table = "commercial_commande_achat_produit"
