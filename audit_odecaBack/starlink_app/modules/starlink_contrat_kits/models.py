from django.db import models

from ..starlink_contrat.models import starlink_contrat
# from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement

class starlink_contrat_kits(models.Model):
    id = models.AutoField(primary_key=True)
    # kit_id  = models.ForeignKey(
    #     StarlinkClientKitAbonnement,
    #     on_delete=models.CASCADE,
    #     null=False,
    #     db_column='kit_id',
    #     related_name='starlink_kits'
    # )
    kit_id=models.IntegerField(null=False, db_column='kit_id')
    abonnement_id =models.IntegerField(null=False, db_column='abonnement_id')
    nbre =models.IntegerField(null=False, db_column='nbre')
    contrat_id = models.ForeignKey(
        starlink_contrat,
        on_delete=models.CASCADE,
        null=False,
        db_column='contrat_id ',
        related_name='starlink_contrat_kits'
    )
   
    class Meta:
        db_table = 'starlink_contrat_kits'
        db_table_comment = 'starlink'
        managed = False

    def __str__(self):
        return f"ID: {self.id}"
