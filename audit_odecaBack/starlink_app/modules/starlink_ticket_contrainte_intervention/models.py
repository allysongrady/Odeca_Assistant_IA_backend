from django.db import models

class starlink_ticket_contrainte_intervention(models.Model):
    id_contrainte = models.BigAutoField(
        primary_key=True,
        db_column='id_contrainte'
    )
    nom_contrainte = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='nom_contrainte'
    )

    class Meta:
        db_table = 'starlink_ticket_contrainte_intervention'
        managed = False 

    def __str__(self):
        return f"{self.id_contrainte} - {self.nom_contrainte}"