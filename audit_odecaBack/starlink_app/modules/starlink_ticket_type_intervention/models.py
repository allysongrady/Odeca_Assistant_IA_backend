from django.db import models

class starlink_ticket_type_intervention(models.Model):
    id_type_intervention = models.BigAutoField(
        primary_key=True,
        db_column='id_type_intervention'
    )
    nom_type_intervention = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='nom_type_intervention'
    )

    class Meta:
        db_table = 'starlink_ticket_type_intervention'
        managed = False 

    def __str__(self):
        return f"{self.id_type_intervention} - {self.nom_type_intervention}"