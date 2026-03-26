from django.db import models

class starlink_ticket_verification_client(models.Model):
    id_verification = models.BigAutoField(
        primary_key=True,
        db_column='id_verification'
    )
    nom_verification = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='nom_verification'
    )

    class Meta:
        db_table = 'starlink_ticket_verification_client'
        managed = False 

    def __str__(self):
        return f"{self.id_verification} - {self.nom_verification}"