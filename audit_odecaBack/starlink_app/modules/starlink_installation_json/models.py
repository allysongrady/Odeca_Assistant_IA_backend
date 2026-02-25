from django.db import models

class starlink_installation_json(models.Model):
    id_json = models.BigAutoField(
        primary_key=True,
        db_column='id_json'
    )
    data_json = models.TextField(
        null=True,
        blank=True,
        db_column='data_json'
    )
    date_insertion= models.DateTimeField(
        auto_now_add=True,
        db_column='date_insertion'
    )
    traite= models.BooleanField(
        default=False,
        db_column='traite'
    )

    class Meta:
        db_table = 'starlink_installation_json'
        managed = False 

    def __str__(self):
        return f"{self.id_json}"
