from django.db import models
from vison_app.modules.vision_realisation.models import vision_realisation as VisionRealisation
 
class vision_realisation_activite(models.Model):
    
    id = models.BigAutoField(
        primary_key=True,
        db_column="id"
    )

    realisation_id = models.ForeignKey(
        VisionRealisation,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="realisation_id"
    )

    description = models.TextField(
        null=True,
        blank=True,
        db_column="description"
    )

    date_debut = models.DateField(
        null=True,
        blank=True,
        db_column="date_debut"
    )

    date_fin = models.DateField(
        null=True,
        blank=True,
        db_column="date_fin"
    )

    class Meta:
        db_table = '"vision"."vision_realisation_activite"'

    def __str__(self):
        return f"Activity {self.id} for Realisation {self.realisation_id}"

