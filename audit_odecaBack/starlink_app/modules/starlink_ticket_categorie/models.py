from django.db import models

class starlink_ticket_categorie(models.Model):
    id_categorie = models.BigAutoField(
        primary_key=True,
        db_column='id_categorie'
    )
    description = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='description'
    )

    class Meta:
        db_table = 'starlink_ticket_categorie'
        managed = False 

    def __str__(self):
        return f"{self.id_categorie} - {self.description}"