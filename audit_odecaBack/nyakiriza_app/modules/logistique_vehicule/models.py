from django.db import models


class LogistiqueVehicule(models.Model):
    """
    Modèle pour la gestion des véhicules utilisés dans les missions logistiques.
    Table: nyakiriza.logistique_vehicule
    """
    vehicule_id = models.AutoField(
        primary_key=True,
        db_column='vehicule_id'
    )
    plaque = models.CharField(
        max_length=30,
        unique=True,
        db_column='plaque',
        help_text="Numéro de plaque d'immatriculation du véhicule"
    )
    marque = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        db_column='marque',
        help_text="Marque du véhicule (ex: Toyota, Nissan)"
    )
    modele = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        db_column='modele',
        help_text="Modèle du véhicule"
    )
    consommation_l100 = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        db_column='consommation_l100',
        help_text="Consommation en litres pour 100 km"
    )
    actif = models.BooleanField(
        default=True,
        db_column='actif',
        help_text="Indique si le véhicule est actuellement actif"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        db_column='created_at'
    )

    class Meta:
        db_table = '"nyakiriza"."logistique_vehicule"'
        managed = False
        verbose_name = "Véhicule"
        verbose_name_plural = "Véhicules"

    def __str__(self):
        return f"{self.plaque} - {self.marque} {self.modele}".strip()
