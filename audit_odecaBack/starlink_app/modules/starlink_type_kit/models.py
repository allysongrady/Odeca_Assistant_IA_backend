from django.db import models

class StarlinkTypeKit(models.Model):
    id = models.SmallAutoField(primary_key=True)
    description = models.TextField(blank=True, null=True)
    nom = models.CharField(max_length=255, blank=True, null=True)
    image = models.CharField(max_length=255, blank=True, null=True)
    htva = models.FloatField(blank=True, null=True)
    tva = models.FloatField(blank=True, null=True)
    ttc = models.FloatField(blank=True, null=True)
    prix = models.FloatField(blank=True, null=True)

    class Meta:
        db_table = 'starlink_type_kit'
        managed = False

    def __str__(self):
        return self.nom or f"Kit {self.id}"