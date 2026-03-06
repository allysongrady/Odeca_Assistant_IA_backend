from django.db import models

class starlink_installation_validation(models.Model):
    id_validation = models.BigAutoField(
        primary_key=True,
        db_column='id_validation'
    )
    desc_validation = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='desc_validation'
    )

    class Meta:
        db_table = 'starlink_installation_validation'
        managed = False 

    def __str__(self):
        return f"{self.id_validation} - {self.desc_validation}"
