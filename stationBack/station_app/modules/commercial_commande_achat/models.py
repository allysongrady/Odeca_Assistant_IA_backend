from django.db import models
from station_app.modules.station_fournisseur.models import station_fournisseur

class commercial_commande_achat(models.Model):
    fournisseur_id = models.ForeignKey(station_fournisseur, on_delete=models.CASCADE, null=True, db_column='fournisseur_id')
    num_ref=models.CharField(max_length=100,null=True,db_column="num_ref")
    type_commande=models.CharField(max_length=100,null=True,db_column="type_commande")
    taux_change = models.FloatField(null=True,db_column="taux_change")
    code_societe=models.CharField(max_length=100,null=True,db_column='code_societe')
    date_commande = models.DateField(null=True, blank=True,db_column="date_commande")
    date_insertion = models.DateTimeField(auto_now_add=True, null=True, blank=True)
  
    class Meta:
        db_table = "commercial_commande_achat"
