from django.db import models
from vison_app.modules.vision_indicateur_cible.models import vision_indicateur_cible
from vison_app.modules.vision_variable_cible.models import vision_variable_cible

class vision_valuer_cible(models.Model):
    id = models.BigAutoField(
        primary_key=True,
        db_column="id"
    )

    id_indicateur_cible = models.ForeignKey(
        vision_indicateur_cible,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_indicateur_cible"
    )

    id_variable_cible = models.ForeignKey(
        vision_variable_cible,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_variable_cible"
    )

    valeur_cible = models.FloatField(
        null=True,
        blank=True,
        db_column="valeur_cible"
    )

    description = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column="description"
    )

    class Meta:
        db_table = '"vision"."vision_valuer_cible"'

    def __str__(self):
        return f"{self.id_indicateur_cible} - {self.valeur_cible}"
        db_table = '"vision"."vision_valuer_cible"'


    def __str__(self):
        return str(self.ID_INDICATIF_CIBLE)
