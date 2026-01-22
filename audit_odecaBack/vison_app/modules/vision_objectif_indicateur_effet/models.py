from django.db import models
from vison_app.modules.vision_objectif.models import vision_objectif
from vison_app.modules.vision_glob_indicateur_effet.models import vision_glob_indicateur_effet

class vision_objectif_indicateur_effet(models.Model):
    id = models.AutoField(
        primary_key=True,
        db_column="id"
    )
    
    id_objectif = models.ForeignKey(
        vision_objectif,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_objectif"
    )
    
    code = models.CharField(
        max_length=10,
        null=True,
        blank=True,
        db_column="code"
    )
    
    id_indicateur_effet = models.ForeignKey(
        vision_glob_indicateur_effet,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_indicateur_effet"
    )

    class Meta:
        db_table = '"vision"."vision_objectif_indicateur_effet"'

    def save(self, *args, **kwargs):
        if not self.code:
            # Générer automatiquement le code
            if self.id_objectif and self.id_indicateur_effet:
                self.code = f"O{self.id_objectif.id}I{self.id_indicateur_effet.id}"
            else:
                # Code par défaut si les relations ne sont pas définies
                self.code = f"OI{self.id or 'NEW'}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.code if self.code else f"Indicateur Effet {self.id}"
