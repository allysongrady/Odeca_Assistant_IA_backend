
from django.db import models
from django.utils import timezone

class MeteoActeurCategorie(models.Model):
    id = models.AutoField(primary_key=True)
    label = models.CharField(max_length=255,null=True, blank=True)
    code = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'meteo_acteur_categorie'
        managed = False
        ordering = ['id']

    def __str__(self):
        return f"ActeurCategorie({self.id})"
