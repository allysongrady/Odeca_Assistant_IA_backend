from django.db import models
from nyakiriza_app.models import TypeEquipement, StatutEquipement
from nyakiriza_app.modules.entrepots.models import entrepots
from nyakiriza_app.modules.project.models import project
from nyakiriza_app.modules.devises.models import devises
from starlink_app.modules.starlink_type_kit.models import StarlinkTypeKit


class equipements(models.Model):
    id = models.AutoField(primary_key=True, db_column="id")
    type_equipement_id = models.ForeignKey(
        TypeEquipement,
        on_delete=models.PROTECT,
        db_column="type_equipement_id",
        related_name="equipements_list",
    )
    # device_id = models.ForeignKey(
    #     devises,
    #     on_delete=models.PROTECT,
    #     db_column="device_id",
    #     related_name="device_id_list",
    # )
    device_id = models.CharField(
        max_length=200,
        db_column="device_id",
        unique=True,
        null=True,
        blank=True
    )
    numero_serie = models.CharField(
        max_length=100,
        db_column="numero_serie",
        unique=True,
        null=True,
        blank=True
    )

    numero_kit = models.CharField(
        max_length=50,
        db_column="numero_kit",
        unique=True,
        null=True,
        blank=True
    )
    ligne_service = models.CharField(
        max_length=100,
        db_column="ligne_service",
        unique=True,
        null=True,
        blank=True
    )
    statut_id = models.ForeignKey(
        StatutEquipement,
        on_delete=models.PROTECT,
        db_column="statut_id",
        default=1,
        related_name="equipements_statut_id"
    )
    entrepot_id = models.ForeignKey(
        entrepots,
        on_delete=models.SET_NULL,
        db_column="entrepot_id",
        null=True,
        blank=True
    )
    categorie_id = models.ForeignKey(
        StarlinkTypeKit,
        on_delete=models.SET_NULL,
        db_column="categorie_kit_id",
        null=True,
        blank=True,
        related_name="equipements",
    )
    projet_id = models.ForeignKey(
        project,
        on_delete=models.SET_NULL,
        db_column="projet_id",
        null=True,
        blank=True
    )
    date_fin_garantie = models.DateField(
        db_column="date_fin_garantie",
        null=True,
        blank=True
    )
    date_creation = models.DateTimeField(
        db_column="date_creation",
        auto_now_add=True
    )
    date_modification = models.DateTimeField(
        db_column="date_modification",
        auto_now=True
    )

    class Meta:
        db_table = 'equipements'
        managed = False

    def __str__(self):
        return f"{self.numero_serie} - {self.device_id}"
