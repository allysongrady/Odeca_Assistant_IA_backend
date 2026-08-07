from django.db import models
from ..starlink_declaration_service.models import StarlinkDeclarationService

class StarlinkDeclarationType(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.TextField(null=False)
    service_id = models.ForeignKey(
        StarlinkDeclarationService,
        on_delete=models.DO_NOTHING,
        null=True,
        blank=True,
        db_column='service_id',
        related_name='declaration_types'
    )
    
    class Meta:
        db_table = 'starlink_declaration_type'
        db_table_comment = 'starlink'
        managed = False
    
    def __str__(self):
        return self.description
