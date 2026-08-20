from django.db import models
from ..starlink_declaration_type.models import StarlinkDeclarationType
from ..starlink_declaration_statut.models import StarlinkDeclarationStatut
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from ..starlink_declaration_service.models import StarlinkDeclarationService

class StarlinkDeclaration(models.Model):
    id = models.AutoField(primary_key=True)
    declaration_type_id = models.ForeignKey(
        StarlinkDeclarationType,
        on_delete=models.DO_NOTHING,
        null=True,
        blank=True,
        db_column='declaration_type_id',
        related_name='declarations'
    )
    service_id = models.ForeignKey(
        StarlinkDeclarationService,
        on_delete=models.DO_NOTHING,
        null=True,
        blank=True,
        db_column='service_id',
    )
    sujet = models.TextField(null=False)
    declaration_statut_id = models.ForeignKey(
        StarlinkDeclarationStatut,
        on_delete=models.DO_NOTHING,
        null=True,
        blank=True,
        db_column='declaration_statut_id',
        related_name='declaration_statut_id'
    )
    commentaire = models.TextField(null=True, blank=True)
    user_id = models.ForeignKey(
        admin_user_new,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column='user_id',
        related_name='declarations'
    )
    created_by = models.ForeignKey(
        admin_user_new,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column='created_by',
        related_name='declarations_created'
    )
    date_creation = models.DateTimeField(auto_now_add=True)
    code_declaration = models.CharField(max_length=100, null=True, blank=True, unique=True)
    # docu_path = models.TextField(null=True, blank=True)
    docu_path=models.FileField(upload_to='declarations/', null=True, blank=True,db_column='docu_path')
    kit_id = models.ForeignKey(
        StarlinkClientKitAbonnement,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column='kit_id',
        related_name='declarations'
    )
    sens_id = models.IntegerField(null=True, blank=True)
    canal_id = models.IntegerField(null=True, blank=True)
    date_ticket=models.DateTimeField(null=True, blank=True)
    en_interne=models.SmallIntegerField(null=True, blank=True,default=0)

    class Meta:
        db_table = 'starlink_declaration'
        db_table_comment = 'starlink'
        managed = False

    def __str__(self):
        return f"{self.sujet} - {self.declaration_statut_id}"
