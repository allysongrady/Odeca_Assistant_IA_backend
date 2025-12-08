from django.db import models
from station_app.modules.syst_produit.models import syst_produit
from station_app.modules.station_station.models import station_station
# from station_app.modules.station_devise.models  import station_devise


class station_prix_produit(models.Model):
    id = models.BigAutoField(primary_key=True)

    produit_id = models.ForeignKey(
        syst_produit,
        on_delete=models.CASCADE,
        db_column='produit_id'
    )

    station_id = models.ForeignKey(
        station_station,
        on_delete=models.CASCADE,
        db_column='station_id'
    )

    # devise_id = models.ForeignKey(
    #     station_devise,
    #     on_delete=models.SET_NULL,
    #     null=True,
    #     db_column='devise_id'
    # )

    code_societe = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    prix_unitaire = models.FloatField(
        null=True,
        blank=True
    )
    
    date_insertion = models.DateTimeField(auto_now_add=True,null=True, blank=True)

    class Meta:
        db_table = 'station_prix_produit'

    def __str__(self):
        return str(self.id)
