from django.db import models

class starlink_echeance(models.Model):
    id = models.BigAutoField(
        primary_key=True,
        db_column='id'
    )
    description = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='description'
    )

    class Meta:
        db_table = 'starlink.starlink_echeance'
        managed = False 

    def __str__(self):
        return f"{self.id} - {self.description}"
