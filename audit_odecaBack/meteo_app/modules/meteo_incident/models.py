from django.db import models
from meteo_app.modules.meteo_alert_interne.models import MeteoAlertInterne
from meteo_app.modules.meteo_weather_stationmeteo.models import MeteoWeatherStationMeteo
from gestionUtilisateur.modules.admin_user.models import admin_user_new

class MeteoIncident(models.Model):
 
    incident_id = models.AutoField(
        primary_key=True,
        db_column='incident_id'
    )
    
    type_incident_id = models.SmallIntegerField(
        db_column='type_incident_id'
    )

    commentaire = models.TextField(
        db_column='commentaire'
    )

    date_save = models.DateTimeField(
        auto_now_add=True,
        db_column='date_save',
    )

    user_id = models.ForeignKey(
        admin_user_new,
        null=True,
        blank=True,
        db_column='user_id',
        on_delete=models.CASCADE
    )

    commentaire_traitement = models.TextField(
        null=True,
        blank=True,
        db_column='commentaire_traitement'
    )

    statut_incident = models.SmallIntegerField(
        blank=True,
        default=1,
        db_column='statut_incident'
    )

    date_traitement = models.DateTimeField(
        null=True,
        blank=True,
        db_column='date_traitement'
    )

    id_alert = models.ForeignKey(
        MeteoAlertInterne,
        null=True,
        blank=True,
        db_column='id_alert',
        on_delete=models.CASCADE,
        related_name='alerts'
    )

    code_intervention = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        db_column='code_intervention'
    )

    class Meta:
        db_table = 'meteo_incident'
        verbose_name = "Incident Météo"

    def __str__(self):
        return f"Incident {self.incident_id} - Station {self.station_id}"