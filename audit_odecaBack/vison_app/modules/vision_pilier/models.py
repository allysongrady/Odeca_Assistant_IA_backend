from django.db import models
from vison_app.modules.vision_institution.models import vision_institution
from vison_app.modules.vision_glob_pilier.models import vision_glob_pilier

class vision_pilier(models.Model):
    id = models.SmallAutoField(
        primary_key=True,
        db_column="id"
    )
    
    id_institution = models.ForeignKey(
        vision_institution,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_institution"
    )
    
    code = models.CharField(
        max_length=10,
        null=True,
        blank=True,
        db_column="code"
    )
    
    id_pilier = models.ForeignKey(
        vision_glob_pilier,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_pilier"
    )

    class Meta:
        db_table = '"vision"."vision_pilier"'

    def save(self, *args, **kwargs):
        if not self.code:
            # Générer automatiquement le code
            if self.id_institution and self.id_pilier:
                institution_code = self.id_institution.code or f"I{self.id_institution.id}"
                pilier_code = self.id_pilier.code or f"P{self.id_pilier.id}"
                self.code = f"{institution_code[:3]}{pilier_code[:3]}"
            else:
                # Code par défaut si les relations ne sont pas définies
                self.code = f"VP{self.id or 'NEW'}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.code if self.code else f"Pilier {self.id}"
