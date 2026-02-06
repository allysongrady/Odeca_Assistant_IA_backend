from django.db import models
from vison_app.modules.vision_valuer_cible.models import vision_valuer_cible
from gestionUtilisateur.modules.admin_user.models import admin_user_new

class vision_realisation(models.Model):
    id = models.BigAutoField(
        primary_key=True,
        db_column="id"
    )

    valeur_cible_id = models.ForeignKey(
        vision_valuer_cible,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="valeur_cible_id"
    )

    valeur_realisation = models.FloatField(
        null=True,
        blank=True,
        db_column="valeur_realisation"
    )

    date_insertion = models.DateTimeField(
        auto_now_add=True,
        db_column="date_insertion"
    )

    # user_id = models.ForeignKey(
    #     admin_user_new,
    #     on_delete=models.CASCADE,
    #     null=True,
    #     blank=True,
    #     related_name="user_realisation_2",
    #     db_column="user_id"
    # )
    
    user_id=models.IntegerField(db_column="user_id", null=True, blank=True)

    class Meta:
        db_table = '"vision"."vision_realisation"'

    def __str__(self):
        return f"Realisation {self.id} - Target: {self.valeur_cible_id}"