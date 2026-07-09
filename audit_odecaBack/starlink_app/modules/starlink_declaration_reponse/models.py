from django.db import models
from ..starlink_declaration.models import StarlinkDeclaration
from ..starlink_declaration_statut.models import StarlinkDeclarationStatut
from gestionUtilisateur.modules.admin_user.models import admin_user_new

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
    user_id = models.ForeignKey(
        admin_user_new,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column='user_id',
        related_name='declaration_reponses'
    )
    date_reponse = models.DateTimeField(auto_now_add=True)
    client_id = models.IntegerField(null=True, blank=True)
    docu_path = models.FileField(null=True, blank=True, upload_to='declaration_reponses/')
    statut = models.IntegerField(null=True, blank=True, default=0)

    class Meta:
        db_table = 'starlink_declaration_reponse'
        db_table_comment = 'starlink'
        managed = False
    
    def __str__(self):
        return f"Réponse {self.id} - Déclaration {self.declaration_id}"
