from django.db import models


class StatutCommande(models.Model):
    statut_commande_id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=100)

    class Meta:
        db_table = '"nyakiriza"."statut_commande"'
        managed = False

    def __str__(self):
        return self.description
