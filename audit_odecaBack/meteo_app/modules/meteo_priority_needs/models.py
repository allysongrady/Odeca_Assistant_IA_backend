from django.db import models

class MeteoPriorityNeeds(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=200)
    created_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "meteo_priority_needs"
        managed = False  # table déjà existante en DB
