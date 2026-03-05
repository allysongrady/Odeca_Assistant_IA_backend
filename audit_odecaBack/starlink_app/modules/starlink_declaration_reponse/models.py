from django.db import models
from ..starlink_declaration.models import StarlinkDeclaration
from ..starlink_declaration_statut.models import StarlinkDeclarationStatut

class StarlinkDeclarationReponse(models.Model):
    id = models.AutoField(primary_key=True)
    declaration_id = models.ForeignKey(
        StarlinkDeclaration,
        on_delete=models.CASCADE,
        null=False,
        db_column='declaration_id',
        related_name='reponses'
    )
    declaration_statut_id = models.ForeignKey(
        StarlinkDeclarationStatut,
        on_delete=models.DO_NOTHING,
        null=False,
        db_column='declaration_statut_id',
        related_name='reponses'
    )
    reponse = models.TextField(null=False)
    date_reponse = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'starlink_declaration_reponse'
        db_table_comment = 'starlink'
        managed = False
    
    def __str__(self):
        return f"Réponse {self.id} - Déclaration {self.declaration_id}"
