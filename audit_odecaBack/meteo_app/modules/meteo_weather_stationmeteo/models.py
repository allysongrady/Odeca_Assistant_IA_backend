from django.db import models
from meteo_app.modules.syst_provinces.models import syst_provinces
class meteo_weather_stationmeteo(models.Model):
    id = models.BigAutoField(primary_key=True)
    station_id = models.CharField(max_length=50)
    description = models.CharField(max_length=20, null=True, blank=True)
    nom = models.CharField(max_length=50)
    persone_nom = models.CharField(max_length=20, null=True, blank=True)
    personne_prenom = models.CharField(max_length=20, null=True, blank=True)
    personne_email = models.CharField(max_length=50, null=True, blank=True)
    personne_tel = models.CharField(max_length=20, null=True, blank=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    timezone = models.CharField(max_length=50)
    province_id = models.ForeignKey(syst_provinces,on_delete=models.CASCADE,db_column="province_id")
    commune_id = models.IntegerField()
    zone_id = models.IntegerField()
    colline_id = models.IntegerField()
    etat_station = models.SmallIntegerField()

    class Meta:
        db_table = "meteo_weather_stationmeteo"

    def __str__(self):
        return self.nom
