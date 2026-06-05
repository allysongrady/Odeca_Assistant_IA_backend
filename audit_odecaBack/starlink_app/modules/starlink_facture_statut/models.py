from django.db import models


class starlink_facture_statut(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=100, null=False, unique=True)

    class Meta:
        db_table = 'starlink_facture_statut'
        managed = False

    def __str__(self):
        return self.description
