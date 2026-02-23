from django.db import models
class MeteoJsonObservation(models.Model):
    id_json = models.BigAutoField(primary_key=True)

    json = models.TextField(null=True, blank=True)
    json_meteo = models.TextField(null=True, blank=True)

    source = models.CharField(  # ✅ nouveau champ
        max_length=50,
        null=True,
        blank=True,
        db_column="source",
    )

    traiter = models.SmallIntegerField(default=0)
    date_insertion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "meteo_json_observation"
