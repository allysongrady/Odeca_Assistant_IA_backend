from django.db import models


class StarlinkStatutValidationPaiement(models.Model):
    id = models.SmallAutoField(primary_key=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        db_table = 'starlink_statut_validation_paiement'
        managed = False
        ordering = ['id']

    def __str__(self):
        return self.description if self.description else f"Statut {self.id}"
