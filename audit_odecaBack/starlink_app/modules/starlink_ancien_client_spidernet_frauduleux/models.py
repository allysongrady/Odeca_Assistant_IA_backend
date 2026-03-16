from django.db import models
from gestionUtilisateur.modules.admin_user.models import admin_user_new


class StarlinkAncienClientSpidernetFrauduleux(models.Model):
    id = models.BigAutoField(primary_key=True)
    nom_client = models.CharField(max_length=100)
    nif = models.CharField(max_length=50, unique=True, null=True, blank=True)
    adresse = models.TextField(null=True, blank=True)
    telephone_client = models.CharField(max_length=50, null=True, blank=True)
    personne_contact = models.CharField(max_length=255, null=True, blank=True)
    telephone_personne_contact = models.CharField(max_length=50, null=True, blank=True)
    email_personne_contact = models.CharField(max_length=255, null=True, blank=True)
    date_resiliation_fibre_optique = models.DateField(null=True, blank=True)
    user_id = models.ForeignKey(
        admin_user_new,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column='user_id'
    )
    date_enregistrement = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'starlink\".\"starlink_ancien_client_spidernet_frauduleux'
        managed = False

    def __str__(self):
        return self.nom_client
