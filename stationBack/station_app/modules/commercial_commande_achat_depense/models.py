from django.db import models
from station_app.modules.commercial_commande_achat.models import commercial_commande_achat
from station_app.modules.commercial_commande_acha_type_depense.models import commercial_commande_acha_type_depense
from station_app.modules.station_devise.models import station_devise

class commercial_commande_achat_depense(models.Model):
    commande_achat_id = models.ForeignKey(commercial_commande_achat, on_delete=models.CASCADE, null=True, db_column='commande_achat_id')
    type_depense_id = models.ForeignKey(commercial_commande_acha_type_depense, on_delete=models.CASCADE, null=True, db_column='type_depense_id')
    devise_id = models.ForeignKey(station_devise, on_delete=models.CASCADE, null=True, db_column='devise_id')
    montant=models.FloatField(null=True,db_column="montant")
    

    class Meta:
        db_table = "commercial_commande_achat_depense"
