from django.db import models
from ..starlink_declaration_type.models import StarlinkDeclarationType


class StarlinkDeclarationCategorie(models.Model):
    id = models.AutoField(primary_key=True)
    type_id = models.ForeignKey(
        StarlinkDeclarationType,
        on_delete=models.CASCADE,
        null=False,
        db_column='type_id',
        related_name='categories'
    )
    nom_categorie = models.CharField(max_length=255, null=False)

    class Meta:
        db_table = 'starlink_declaration_categorie'
        db_table_comment = 'starlink'
        managed = False

    def __str__(self):
        return self.nom_categorie
