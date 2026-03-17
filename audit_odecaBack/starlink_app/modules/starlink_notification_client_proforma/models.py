from django.db import models
from starlink_app.modules.starlink_proforma_client.models import starlink_proforma_client
from gestionUtilisateur.modules.admin_user.models import admin_user_new


class starlink_notification_client_proforma(models.Model):
    id_notification = models.AutoField(primary_key=True)
    id_proforma_client = models.ForeignKey(
        starlink_proforma_client,
        on_delete=models.CASCADE,
        db_column='id_proforma_client'
    )
    userid = models.ForeignKey(
        admin_user_new,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='userid'
    )
    sujet = models.CharField(max_length=255)
    body = models.TextField()
    document_path = models.CharField(max_length=255, null=True, blank=True)
    date_envoi = models.DateTimeField(auto_now_add=True)
    est_envoye = models.BooleanField(default=False)
    email = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = '"starlink"."starlink_notification_client_proforma"'
        managed = False

    def __str__(self):
        return f"Notification #{self.id_notification} - {self.sujet}"
