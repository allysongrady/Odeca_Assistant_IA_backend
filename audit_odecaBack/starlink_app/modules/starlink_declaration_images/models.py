from django.db import models
from ..starlink_declaration.models import StarlinkDeclaration

class StarlinkDeclarationImages(models.Model):
    id = models.AutoField(primary_key=True)
    declaration_id = models.ForeignKey(
        StarlinkDeclaration,
        on_delete=models.CASCADE,
        null=False,
        db_column='declaration_id',
        related_name='images'
    )
    image = models.FileField(upload_to='declarations/', null=True, blank=True,db_column='docu_path')

    class Meta:
        db_table = 'starlink_declaration_images'
        db_table_comment = 'starlink'
        managed = False

    def __str__(self):
        return f"Image {self.id} - Déclaration {self.declaration_id_id}"
