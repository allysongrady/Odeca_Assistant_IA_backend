from django.db import models

class starlink_ticket_zone_impactee(models.Model):
    id_zone_impactee = models.BigAutoField(
        primary_key=True,
        db_column='id_zone_impactee'
    )
    nom_zone_impactee = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='nom_zone_impactee'
    )

    class Meta:
        db_table = 'starlink_ticket_zone_impactee'
        managed = False 

    def __str__(self):
        return f"{self.id_zone_impactee} - {self.nom_zone_impactee}"