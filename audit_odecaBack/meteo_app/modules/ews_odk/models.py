from django.db import models

class MeteoJsonObservation(models.Model):
    id_json = models.BigAutoField(primary_key=True)

    # Mieux pour PostgreSQL: JSONField (au lieu de TextField)
    json = models.TextField()

    # 0 = pas traité, 1 = traité, 2 = erreur (optionnel)
    traiter = models.SmallIntegerField(default=0)

    date_insertion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "meteo_json_observation"

    def __str__(self):
        return f"Obs#{self.id_json} traiter={self.traiter}"
