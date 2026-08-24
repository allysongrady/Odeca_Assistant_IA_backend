from django.db import models

from gestionUtilisateur.models import admin_user
from nyakiriza_app.modules.fournisseur.models import fournisseur
from nyakiriza_app.modules.statut_commande.models import StatutCommande
from nyakiriza_app.models import TypeEquipement


class Commande(models.Model):
    commande_id = models.AutoField(primary_key=True)
    reference = models.CharField(max_length=100, blank=True, null=True)
    fournisseur_id = models.ForeignKey(
        fournisseur,
        on_delete=models.PROTECT,
        db_column="fournisseur_id",
        related_name="commandes",
    )
    date_commande = models.DateField()
    date_livraison_prevue = models.DateField(null=True, blank=True)
    statut_commande_id = models.ForeignKey(
        StatutCommande,
        on_delete=models.PROTECT,
        db_column="statut_commande_id",
        related_name="commandes",
    )
    type_equipement_id = models.ForeignKey(
        TypeEquipement,
        on_delete=models.PROTECT,
        db_column="type_equipement_id",
        related_name="commandes",
        null=True,
        blank=True,
    )

    quantite = models.IntegerField(null=True, blank=True, default=0)
    
    piece_jointe = models.FileField(
        upload_to="commande/piece_jointe", blank=True, db_column="piece_jointe"
    )
    observation = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    utilisateur_id = models.ForeignKey(admin_user, on_delete=models.SET_NULL, null=True, blank=True, db_column="utilisateur_id", related_name="user")

    class Meta:
        db_table = '"nyakiriza"."commande"'
        managed = False

    def __str__(self):
        return self.reference
