from django.db import models
from station_app.modules.syst_produit.models import syst_produit
from station_app.modules.station_type_fournisseur.models import station_type_fournisseur
from localisation_app.modules.syst_pays.models import syst_pays


class station_fournisseur(models.Model):
    id = models.BigAutoField(primary_key=True,null=False, db_column='id')

    produit_id = models.ForeignKey(
        syst_produit,
        on_delete=models.CASCADE,
        db_column='produit_id',
        null=True, blank=True
    )

    type_fournisseur_id = models.ForeignKey(
        station_type_fournisseur,
        on_delete=models.CASCADE,
        db_column='type_fournisseur_id'
    )


    code_societe = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        db_column='code_societe'
    )

    nom_fournisseur = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        db_column='nom_fournisseur'
    )
    telephone = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        db_column='telephone'
    )
    email = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        db_column='email'
    )
    pays_id = models.ForeignKey(
        syst_pays,
        on_delete=models.SET_DEFAULT,null=True, blank=True,
        db_column='pays_id'
    )
    
    date_insertion = models.DateTimeField(auto_now_add=True,null=True, blank=True)

    class Meta:
        db_table = 'station_fournisseur'

    def __str__(self):
        return str(self.id)
