from django.db import models

from gestionUtilisateur.modules.admin_user.models import admin_user_new

class vision_institution(models.Model):
    id = models.SmallAutoField(primary_key=True)
    description = models.CharField(max_length=255, null=True, blank=True)
    admin_id = models.CharField(max_length=255, null=True, blank=True)
    # admin_id=models.ForeignKey(
    #     admin_user_new,
    #     on_delete=models.CASCADE,
    #     null=True,
    #     blank=True,
    #     related_name='admin_institution',
    #     db_column='admin_id'
    # )

    class Meta:
        db_table = '"vision"."vision_institution"' 
        verbose_name = "Vision Institution"
        verbose_name_plural = "Visions Institution"

    def __str__(self):
        return self.admin_id or f"Vision {self.id}"
