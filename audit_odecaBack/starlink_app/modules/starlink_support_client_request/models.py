from django.db import models
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from starlink_app.modules.starlink_client.models import StarlinkClient
from starlink_app.modules.starlink_support_appel_canal.models import starlink_support_appel_canal
from starlink_app.modules.starlink_canaux.models import StarlinkCanaux
from starlink_app.modules.starlink_support_status.models import starlink_support_status

class starlink_support_client_request(models.Model):
    id = models.BigAutoField(primary_key=True)
    date_contact = models.DateField(null=True, blank=True)
    client_id = models.ForeignKey(StarlinkClient, on_delete=models.SET_NULL, blank=True, null=True, db_column='client_id')
    canal_connaissance_id = models.ForeignKey(StarlinkCanaux, on_delete=models.SET_NULL, blank=True, null=True, db_column='canal_connaissance_id')
    appel_canal_id = models.ForeignKey(starlink_support_appel_canal, on_delete=models.SET_NULL, blank=True, null=True, db_column='appel_canal_id')
    user_id=models.ForeignKey(admin_user_new, on_delete=models.SET_NULL, blank=True, null=True, db_column='user_id')
    date_insertion = models.DateTimeField(auto_now_add=True)
    statut = models.ForeignKey(starlink_support_status, on_delete=models.SET_NULL, blank=True, null=True, db_column='statut')

    class Meta:
        db_table = 'starlink_support_client_request'
        ordering = ['-date_insertion']

    def __str__(self):
        return f"Request {self.id} - Client {self.client_id} - Status {self.statut.description if self.statut else 'N/A'}"
