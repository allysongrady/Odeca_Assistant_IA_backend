from django.db import models

class starlink_ticket_priorite(models.Model):
    id_priorite = models.BigAutoField(
        primary_key=True,
        db_column='id_priorite'
    )
    nom_priorite = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='nom_priorite'
    )

    class Meta:
        db_table = 'starlink_ticket_priorite'
        managed = False 

    def __str__(self):
        return f"{self.id_priorite} - {self.nom_priorite}"