
from django.db import models

from meteo_app.modules.meteo_diffusion_acteurs.models import MeteoDiffusionActeurs
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from meteo_app.modules.meteo_diffusion_canal.models import MeteoDiffusionCanal
from meteo_app.modules.meteo_alert.models import MeteoAlert


class MeteoDiffusionAlert(models.Model):
    diffusion_alert_id = models.BigAutoField(primary_key=True, db_column="diffusion_alert_id")
    alert_id = models.ForeignKey(MeteoAlert, on_delete=models.CASCADE, null=False, db_column="alert_id")
    cible_id = models.ForeignKey(MeteoDiffusionActeurs,null=True,blank=True,db_column='cible_id',on_delete=models.CASCADE,related_name='diffusion_cible')
    message = models.TextField(null=False, db_column="message")
    canal_id = models.ForeignKey(MeteoDiffusionCanal,null=True,blank=True,db_column='canal_id',on_delete=models.CASCADE,related_name='diffusion_canal')
    statut = models.IntegerField(null=False, default=1, db_column="statut")  # 1=en attente, 2=reçu

    user_id = models.ForeignKey(admin_user_new,null=True,blank=True,db_column='user_id',on_delete=models.CASCADE,related_name='diffusion_alert_users')

    date_created = models.DateTimeField(null=True, blank=True, db_column="date_created")

    class Meta:
        db_table = "meteo_diffusion_alert"
        app_label = "meteo_app"
        managed = False

    def __str__(self):
        return f"{self.message} "
