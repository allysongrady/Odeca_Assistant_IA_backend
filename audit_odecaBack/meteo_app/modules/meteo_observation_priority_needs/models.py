from django.db import models

class MeteoObservationPriorityNeeds(models.Model):
    id = models.AutoField(primary_key=True)
    indicator_measure_id = models.IntegerField()
    priority_needs_id = models.IntegerField()
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = "meteo_observation_priority_needs"
        managed = False
        # Recommandé si tu ajoutes un UNIQUE en DB:
        # constraints = [
        #     models.UniqueConstraint(
        #         fields=["indicator_measure_id", "priority_needs_id"],
        #         name="uq_measure_need"
        #     )
        # ]
