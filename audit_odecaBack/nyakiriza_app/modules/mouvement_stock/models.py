from django.db import models

from gestionUtilisateur.models import admin_user
from nyakiriza_app.models import TypeEquipement
from starlink_app.modules.starlink_type_mouvement.models import starlink_type_mouvement
from nyakiriza_app.modules.commande.models import Commande


class MouvementStock(models.Model):
    mouvement_stock_id = models.AutoField(primary_key=True)
    type_equipement_id = models.ForeignKey(
        TypeEquipement,
        on_delete=models.PROTECT,
        db_column="type_equipement_id",
        related_name="mouvements_stock",
    )
    commande_id = models.ForeignKey(
        Commande,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="commande_id",
        related_name="mouvements_stock",
    )
    type_mouvement_id = models.ForeignKey(
        starlink_type_mouvement,
        on_delete=models.PROTECT,
        db_column="type_mouvement_id",
        related_name="mouvements_stock",
    )
    stock_avant = models.IntegerField(null=True, blank=True, default=0)
    quantite_ajoute = models.IntegerField(null=True, blank=True)
    stock_apres = models.IntegerField(null=True, blank=True)
    date_mouvement = models.DateTimeField(auto_now_add=True)
    utilisateur_id = models.ForeignKey(
        admin_user,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="utilisateur_id",
        related_name="mouvements_stock",
    )
    observation = models.TextField(null=True, blank=True)

    class Meta:
        db_table = '"nyakiriza"."mouvement_stock"'
        managed = False

    def __str__(self):
        return f"Mouvement stock {self.mouvement_stock_id}"
