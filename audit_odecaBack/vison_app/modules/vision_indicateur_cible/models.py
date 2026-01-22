from django.db import models
from vison_app.modules.vision_objectif_indicateur_effet.models import vision_objectif_indicateur_effet
from vison_app.modules.vision_frequence.models import vision_frequence
from vison_app.modules.vision_agence_responsable.models import vision_agence_responsable
from vison_app.modules.vision_glob_indicateur_cible.models import vision_glob_indicateur_cible

class vision_indicateur_cible(models.Model):
    id = models.AutoField(
        primary_key=True,
        db_column="id"
    )

    id_indicateur_effet = models.ForeignKey(
        vision_objectif_indicateur_effet,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_indicateur_effet"
    )

    code = models.CharField(
        max_length=10,
        null=True,
        blank=True,
        db_column="code"
    )
    
    val_reference = models.FloatField(
        null=True, 
        blank=True, 
        db_column="val_reference"
    )
    
    annee_val_reference = models.IntegerField(
        null=True, 
        blank=True, 
        db_column="annee_val_reference"
    )
    
    source_collecte = models.CharField(
        max_length=255, 
        null=True, 
        blank=True, 
        db_column="source_collecte"
    )
    
    frequence_id = models.ForeignKey(
        vision_frequence,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="frequence_id"
    )
    
    responsable_id = models.ForeignKey(
        vision_agence_responsable,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="responsable_id"
    )

    id_indicateur_cible = models.ForeignKey(
        vision_glob_indicateur_cible,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="id_indicateur_cible"
    )

    class Meta:
        db_table = '"vision"."vision_indicateur_cible"'

    def save(self, *args, **kwargs):
        if not self.code:
            # Générer automatiquement le code
            if self.id_indicateur_effet:
                self.code = f"IC{self.id_indicateur_effet.id}_{self.id or 'NEW'}"
            else:
                # Code par défaut si la relation n'est pas définie
                self.code = f"IC{self.id or 'NEW'}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.code if self.code else f"Indicateur {self.id}"
