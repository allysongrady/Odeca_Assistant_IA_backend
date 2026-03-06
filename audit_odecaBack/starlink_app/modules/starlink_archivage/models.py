from django.db import models
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from starlink_app.modules.starlink_achivage_type_document.models import starlink_achivage_type_document
from ..starlink_client.models import StarlinkClient

class starlink_archivage(models.Model):
    id = models.SmallAutoField(primary_key=True)

    metadonnees = models.JSONField(
        blank=True,
        null=True,
        db_column="metadonnees"
    )

    id_type_doc = models.ForeignKey(
        starlink_achivage_type_document,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        db_column="id_type_doc"
    )
    user_id = models.ForeignKey(
        admin_user_new,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        db_column="user_id"
    )

    client_id = models.ForeignKey(StarlinkClient,on_delete=models.SET_NULL,null=True,blank=True,db_column="client_id")

    document= models.FileField(
        upload_to='archivage_documents/',
        blank=True,
        null=True,
        db_column="document"
    )
    date_insertion = models.DateTimeField(
        auto_now_add=True,
        db_column="date_insertion"
    )

    class Meta:
        db_table = "starlink_archivage"  # ⚠️ important
        ordering = ["id"]
        verbose_name = "Archivage Starlink"
        verbose_name_plural = "Archivages Starlink"

    def __str__(self):
        return f"Archivage {self.user_id} - {self.id_type_doc} - {self.date_insertion}"
