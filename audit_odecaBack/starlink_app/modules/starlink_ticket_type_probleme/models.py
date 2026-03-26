from django.db import models

class starlink_ticket_type_probleme(models.Model):
    id_type_probleme = models.BigAutoField(
        primary_key=True,
        db_column='id_type_probleme'
    )
    nom_type_probleme = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='nom_type_probleme'
    )

    class Meta:
        db_table = 'starlink_ticket_type_probleme'
        managed = False 

    def __str__(self):
        return f"{self.id_type_probleme} - {self.nom_type_probleme}"