from django.db import models
from vison_app.modules.vision_realisation.models import vision_realisation 
from vison_app.modules.vision_realisation_statut.models import vision_realisation_statut
from gestionUtilisateur.modules.admin_user.models import admin_user_new


class vision_realisation_traitement(models.Model):
    id = models.BigAutoField(
        primary_key=True,
        db_column="id"
    )

    realisation_id = models.ForeignKey(
        vision_realisation,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="realisation_id"
    )
    statut_id = models.ForeignKey(
        vision_realisation_statut,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="statut_id"
    )
    user_id = models.ForeignKey(
        admin_user_new,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="user_id"
    )

    commentaire = models.TextField(null=True,blank=True,db_column="commentaire")
    date_insertion=models.DateTimeField(auto_now_add=True,null=True)

    class Meta:
        db_table = '"vision"."vision_realisation_traitement"'

    def __str__(self):
        return self.commentaire
    