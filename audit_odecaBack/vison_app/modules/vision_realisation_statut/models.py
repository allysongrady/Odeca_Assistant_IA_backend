from django.db import models


class vision_realisation_statut(models.Model):
    id = models.SmallAutoField(primary_key=True)
    description = models.CharField(max_length=255, null=True, blank=True)
    niveau = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = '"vision"."vision_realisation_statut"'
        verbose_name = "Vision Réalisation Statut"
        verbose_name_plural = "Visions Réalisation Statuts"

    def __str__(self):
        return self.description or f"Statut {self.id}"
