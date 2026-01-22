from django.db import models
from vison_app.modules.vision_pilier.models import vision_pilier
from vison_app.modules.vision_glob_objectif.models import vision_glob_objectif

class vision_objectif(models.Model):
    id = models.AutoField(
        primary_key=True,
        db_column="id"
    )
    
    id_pilier = models.ForeignKey(
        vision_pilier,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_pilier"
    )
    
    code = models.CharField(
        max_length=10,
        null=True,
        blank=True,
        db_column="code"
    )
    
    id_objectif = models.ForeignKey(
        vision_glob_objectif,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_objectif"
    )

    class Meta:
        db_table = '"vision"."vision_objectif"'

    def save(self, *args, **kwargs):
        if not self.code:
            # Générer automatiquement le code
            if self.id_pilier and self.id_objectif:
                self.code = f"P{self.id_pilier.id}O{self.id_objectif.id}"
            else:
                # Code par défaut si les relations ne sont pas définies
                self.code = f"VO{self.id or 'NEW'}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.code if self.code else f"Objectif {self.id}"
