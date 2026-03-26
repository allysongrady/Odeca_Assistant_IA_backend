from django.db import models

class starlink_ticket_incident_nature(models.Model):
    id_nature_incident = models.BigAutoField(
        primary_key=True,
        db_column='id_nature_incident'
    )
    nom_nature_incident = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='nom_nature_incident'
    )

    class Meta:
        db_table = 'starlink_ticket_incident_nature'
        managed = False 

    def __str__(self):
        return f"{self.id_nature_incident} - {self.nom_nature_incident}"