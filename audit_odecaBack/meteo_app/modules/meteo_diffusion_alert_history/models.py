from django.db import models
from django.utils import timezone

from gestionUtilisateur.modules.admin_user.models import admin_user_new
from meteo_app.modules.meteo_diffusion_alert.models import MeteoDiffusionAlert


class MeteoDiffusionAlertHistory(models.Model):
    """
    Historique minimal diffusion / accusé de réception.
    Table: meteo.meteo_diffusion_alert_history
    """

    history_id = models.BigAutoField(primary_key=True)

    diffusion_alert_id = models.ForeignKey(MeteoDiffusionAlert, on_delete=models.CASCADE, null=False, db_column="diffusion_alert_id", related_name="history_entries")
    statut = models.IntegerField(null=True,blank=True,db_column='statut')
    user_id = models.ForeignKey(admin_user_new,null=True,blank=True,db_column='user_id',on_delete=models.CASCADE,related_name='diffusion_alert_history_users')
    diffusion_alert_id = models.ForeignKey(
        MeteoDiffusionAlert,
        on_delete=models.CASCADE,
        null=False,
        db_column="diffusion_alert_id",
        related_name="history_entries",
    )

    statut = models.IntegerField(null=True, blank=True, db_column='statut')

    user_id = models.ForeignKey(
        admin_user_new,
        null=True,
        blank=True,
        db_column='user_id',
        on_delete=models.CASCADE,
        related_name='diffusion_alert_histories',  # ✅ CHANGÉ
    )

    date_insertion = models.DateTimeField(default=timezone.now, db_index=True)

    class Meta:
        db_table = "meteo_diffusion_alert_history"
        managed = False
        ordering = ["-date_insertion"]

    def __str__(self) -> str:
        return f"History#{self.history_id} diffusion={self.diffusion_alert_id_id} statut={self.statut}"
