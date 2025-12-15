from django.db import models
from station_app.modules.commercial_catalogue_produit.models import commercial_catalogue_produit
from station_app.modules.commercial_boutique.models import commercial_boutique

class commercial_stock_in(models.Model):
    id = models.BigAutoField(primary_key=True)
    boutique_id = models.ForeignKey(commercial_boutique, on_delete=models.SET_NULL, null=True, db_column='boutique_id')
    produit_id = models.ForeignKey(commercial_catalogue_produit, on_delete=models.SET_NULL, null=True, db_column='produit_id')
    quantite = models.FloatField(null=True, blank=True)
    prix_vente = models.FloatField(null=True, blank=True)
    code_societe = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'commercial_stock_in'
        verbose_name = "Commercial Stock In"
        verbose_name_plural = "Commercial Stock In"

        
        # constraints = [
        #     models.UniqueConstraint(
        #         fields=["produit_id", "boutique_id", "code_societe"],
        #         name="unique_stock_produit_boutique_societe"
        #     )
        # ]


    def __str__(self):
        return f"StockIn #{self.id}"
