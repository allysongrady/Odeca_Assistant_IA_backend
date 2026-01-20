from django.db import models

class vision_agence_responsable(models.Model):
    id = models.IntegerField(primary_key=True)  
    
    nom = models.CharField(max_length=255, null=True, blank=True)
    description = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = '"vision"."vision_agence_responsable"'
        verbose_name = "Vision Agence Responsable"
        verbose_name_plural = "Visions Agence Responsable"

    def __str__(self):
        return self.nom or f"Agence {self.id}"
