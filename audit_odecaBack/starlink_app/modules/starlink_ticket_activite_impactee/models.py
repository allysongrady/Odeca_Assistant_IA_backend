from django.db import models

class starlink_ticket_activite_impactee(models.Model):
    id_activite = models.BigAutoField(
        primary_key=True,
        db_column='id_activite'
    )
    nom_activite = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='nom_activite'
    )

    class Meta:
        db_table = 'starlink_ticket_activite_impactee'
        managed = False 

    def __str__(self):
        return f"{self.id_activite} - {self.nom_activite}"