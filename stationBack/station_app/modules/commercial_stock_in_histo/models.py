from django.db import models
from gestionUtilisateur.models import admin_user
from station_app.modules.syst_produit.models import syst_produit
from station_app.modules.commercial_boutique.models import commercial_boutique
from station_app.modules.commercial_commande_achat.models import commercial_commande_achat
from station_app.modules.commercial_catalogue_produit.models import commercial_catalogue_produit

class commercial_stock_in_histo(models.Model):
    id = models.BigAutoField(primary_key=True)
    boutique_id = models.ForeignKey(commercial_boutique, on_delete=models.SET_NULL, null=True, db_column='boutique_id')
    produit_id = models.ForeignKey(commercial_catalogue_produit, on_delete=models.SET_NULL, null=True, db_column='produit_id')
    qte_initial = models.FloatField(null=True, blank=True)
    qte_add = models.FloatField(null=True, blank=True)
    qte_final = models.FloatField(null=True, blank=True)
    prix_vente_new = models.FloatField(null=True, blank=True)
    prix_vente_old = models.FloatField(null=True, blank=True)
    code_societe = models.CharField(max_length=255, null=True, blank=True)
    date_insertion = models.DateTimeField(auto_now_add=True, blank=True)
    user_id = models.ForeignKey(admin_user, on_delete=models.CASCADE, null=True, db_column='user_id')
    commande_achat_id = models.ForeignKey(commercial_commande_achat, on_delete=models.SET_NULL, null=False, db_column='commande_achat_id')

    class Meta:
        db_table = 'commercial_stock_in_histo'
        verbose_name = "Commercial Stock In Historique"
        verbose_name_plural = "Commercial Stock In Historique"

    def __str__(self):
        return f"Histo #{self.id}"

