from django.db import models

class StarlinkTypeAbonnement(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=255, blank=True, null=True)
    prix_htva = models.FloatField(blank=True, null=True)
    tva = models.FloatField(blank=True, null=True)
    prix_ttc = models.FloatField(blank=True, null=True)
    prix_bif = models.FloatField(blank=True, null=True)

    class Meta:
        db_table = 'starlink_type_abonnement'
        managed = False

    def __str__(self):
        return self.description or f"Abonnement {self.id}"