from django.db import models
from ..starlink_declaration.models import StarlinkDeclaration
from ..starlink_declaration_statut.models import StarlinkDeclarationStatut


class StarlinkDeclarationImages(models.Model):
    id = models.AutoField(primary_key=True)
    declaration_id = models.ForeignKey(
        StarlinkDeclaration,
        on_delete=models.CASCADE,
        null=False,
        db_column='declaration_id',
        related_name='images'
    )
    image = models.FileField(upload_to='declarations/', null=True, blank=True,db_column='image')
    declaration_statut_id = models.ForeignKey(
            StarlinkDeclarationStatut,
            on_delete=models.DO_NOTHING,
            null=True,
            blank=True,
            db_column='declaration_statut_id',
            related_name='declarations'
        )

    class Meta:
        db_table = 'starlink_declaration_images'
        db_table_comment = 'starlink'
        managed = False

    def __str__(self):
        return f"Image {self.id} - Déclaration {self.declaration_id}"
