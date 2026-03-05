from django.db import models

class starlink_maintenance_json(models.Model):
    json_id = models.BigAutoField(
        primary_key=True,
        db_column='json_id'
    )

    json = models.TextField(
        null=True,
        blank=True,
        db_column='json'
    )

    statut = models.IntegerField(
        default=0,
        db_column='statut'
    )

    date_insertion = models.DateTimeField(
        auto_now_add=True,
        db_column='date_insertion'
    )

    class Meta:
        db_table = 'starlink_maintenance_json'
        managed = False

    def __str__(self):
        return f"{self.json_id}"