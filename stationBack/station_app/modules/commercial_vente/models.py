from django.db import models
from gestionUtilisateur.models import admin_user
from station_app.modules.commercial_boutique.models import commercial_boutique

class commercial_vente(models.Model):
    id = models.BigAutoField(primary_key=True)
    boutique_id = models.ForeignKey(commercial_boutique, on_delete=models.CASCADE, null=True, db_column='boutique_id')
    user_id = models.ForeignKey(admin_user, on_delete=models.CASCADE, null=True, db_column='user_id')


    mode_paiement=models.CharField(max_length=200,null=True,db_column="mode_paiement")
    vente_code=models.CharField(max_length=200,null=True,db_column="vente_code")
    code_societe=models.CharField(max_length=200,null=True,db_column="code_societe")
    date_vente=models.DateTimeField(auto_now_add=True,db_column="date_vente")
    montant_paye=models.FloatField(null=True,db_column="montant_paye")
    montant_remise=models.FloatField(null=True,db_column="montant_remise")
    montant_produit=models.FloatField(null=True,db_column="montant_produit")
    class Meta:
        db_table = "commercial_vente"
