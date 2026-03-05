from django.db import models
from gestionUtilisateur.modules.admin_user.models import admin_user_new


class StarlinkGestionnaires(models.Model):
    id = models.SmallAutoField(primary_key=True)
    
    description = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        db_column="description"
    )

    user_id = models.ForeignKey(
        admin_user_new,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        db_column="user_id"
    )

    class Meta:
        db_table = "starlink_gestionnaires"  # ⚠️ important
        ordering = ["id"]
        verbose_name = "Gestionnaire Starlink"
        verbose_name_plural = "Gestionnaires Starlink"

    def __str__(self):
        return f"Gestionnaire {self.user_id} - {self.description}"