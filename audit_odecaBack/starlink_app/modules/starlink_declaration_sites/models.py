from django.db import models

from starlink_app.modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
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
    # site_id = models.IntegerField(null=False)
    site_id = models.ForeignKey(
        StarlinkClientKitAbonnement,
        on_delete=models.CASCADE,
        null=False,
        db_column='site_id',
        related_name='sites'
    )

    class Meta:
        db_table = 'starlink_declaration_sites'
        db_table_comment = 'starlink'
        managed = False

    def __str__(self):
        return f"Site {self.id} - Déclaration {self.declaration_id_id}"
