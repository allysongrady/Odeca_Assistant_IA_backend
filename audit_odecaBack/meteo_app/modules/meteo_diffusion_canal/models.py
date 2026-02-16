
from django.db import models

class MeteoDiffusionCanal(models.Model):
    canal_id = models.AutoField(primary_key=True, db_column="canal_id")
    canal_nom = models.CharField(max_length=50, null=False, db_column="canal_nom")

    class Meta:
        db_table = "meteo.meteo_diffusion_canal"  # schema.table
        app_label = "meteo_app"
        managed = False

    def __str__(self):
        return f"{self.canal_id} - {self.canal_nom}"
