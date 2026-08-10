from django.db import models

from localisation_app.modules.syst_pays.models import syst_pays
from nyakiriza_app.modules.devises.models import devises


class fournisseur(models.Model):
    id = models.BigAutoField(primary_key=True)

    raison_sociale = models.CharField(max_length=200)
    nom_commercial = models.CharField(max_length=200, null=True, blank=True)

    personne_contact = models.CharField(max_length=150, null=True, blank=True)
    fonction_contact = models.CharField(max_length=100, null=True, blank=True)

    telephone = models.CharField(max_length=30, null=True, blank=True)
    email = models.CharField(max_length=150, null=True, blank=True)
    site_web = models.CharField(max_length=200, null=True, blank=True)

    pays_id = models.ForeignKey(syst_pays, on_delete=models.SET_NULL,db_column="pays_id", null=True, blank=True)
    ville = models.CharField(max_length=100, null=True, blank=True)
    adresse = models.TextField(null=True, blank=True)

    numero_rc = models.CharField(max_length=100, null=True, blank=True)
    numero_nif = models.CharField(max_length=100, null=True, blank=True)

    mode_paiement = models.CharField(max_length=100, null=True, blank=True)
    devise_id = models.ForeignKey(devises, on_delete=models.SET_NULL,db_column="devise_id", null=True, blank=True)

    actif = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'fournisseur'
        managed = False

    def __str__(self):
        return self.raison_sociale