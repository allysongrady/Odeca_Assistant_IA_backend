# models.py (version avec ForeignKey)
from django.db import models

from gestionUtilisateur.modules.admin_user.models import admin_user_new
from starlink_app.modules.contact_client.models import ContactClient
from starlink_app.modules.statut_contact_client.models import StatutContactClient


class HistoriqueContactClient(models.Model):
    ID_ISTORIQUE_CONTACT = models.AutoField(primary_key=True, db_column='ID_ISTORIQUE_CONTACT')
    ID_CONTACT_CLIENT = models.ForeignKey(
        ContactClient,
        on_delete=models.CASCADE,
        db_column='ID_CONTACT_CLIENT'
    )
    STATUT_ID = models.ForeignKey(
        StatutContactClient,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column='STATUT_ID'
    )
    USER_ID = models.ForeignKey(
        admin_user_new,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column='USER_ID'
    )
    COMMENTAIRE = models.TextField(null=True, blank=True, db_column='COMMENTAIRE')
    DATE_INSERTION = models.DateTimeField(auto_now_add=True, db_column='DATE_INSERTION')
    
    class Meta:
        db_table = 'historique_contact_client'
    
    def __str__(self):
        return f"Historique {self.COMMENTAIRE}"