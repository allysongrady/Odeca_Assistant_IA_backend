from django.db import models
from ..starlink_declaration.models import StarlinkDeclaration
from ..starlink_declaration_statut.models import StarlinkDeclarationStatut
from gestionUtilisateur.modules.admin_user.models import admin_user_new

class StarlinkDeclarationHistorique(models.Model):
    id = models.AutoField(primary_key=True)
    statut_id = models.ForeignKey(
        StarlinkDeclarationStatut,
        on_delete=models.DO_NOTHING,
        null=False,
        db_column='statut_id',
        related_name='historiques'
    )
    declaration_id = models.ForeignKey(
        StarlinkDeclaration,
        on_delete=models.CASCADE,
        null=False,
        db_column='declaration_id',
        related_name='historiques'
    )
    date_insertion = models.DateTimeField(auto_now_add=True)
    user_id = models.ForeignKey(
        admin_user_new,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column='user_id',
        related_name='declaration_historiques'
    )
    commentaire = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'starlink_declaration_historique'
        db_table_comment = 'starlink'
        managed = False

    def __str__(self):
        return f"Historique {self.id} - Déclaration {self.declaration_id_id}"
