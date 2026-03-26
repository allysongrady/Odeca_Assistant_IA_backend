from django.db import models

class starlink_ticket_type_demande_package(models.Model):
    id_type_demande = models.BigAutoField(
        primary_key=True,
        db_column='id_type_demande'
    )
    nom_type_demande = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='nom_type_demande'
    )

    class Meta:
        db_table = 'starlink_ticket_type_demande_package'
        managed = False 

    def __str__(self):
        return f"{self.id_type_demande} - {self.nom_type_demande}"