from django.db import models
from ..starlink_declaration.models import StarlinkDeclaration

class StarlinkDeclarationSites(models.Model):
    id = models.AutoField(primary_key=True)
    declaration_id = models.ForeignKey(
        StarlinkDeclaration,
        on_delete=models.CASCADE,
        null=False,
        db_column='declaration_id',
        related_name='sites'
    )
    site_id = models.IntegerField(null=False)

    class Meta:
        db_table = 'starlink_declaration_sites'
        db_table_comment = 'starlink'
        managed = False

    def __str__(self):
        return f"Site {self.id} - Déclaration {self.declaration_id_id}"
