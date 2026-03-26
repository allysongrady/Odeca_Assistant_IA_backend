from django.db import models

class starlink_ticket_but_intervention(models.Model):
    id_but_intervention = models.BigAutoField(
        primary_key=True,
        db_column='id_but_intervention'
    )
    nom_but_intervention = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='nom_but_intervention'
    )

    class Meta:
        db_table = 'starlink_ticket_but_intervention'
        managed = False 

    def __str__(self):
        return f"{self.id_but_intervention} - {self.nom_but_intervention}"