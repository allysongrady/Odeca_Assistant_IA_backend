
from django.db import models

class SystFonction(models.Model):
    id = models.AutoField(primary_key=True,db_column="id")
    description = models.CharField(max_length=255,null=False,db_column="description")

    class Meta:
        db_table = 'syst_fonction'
        verbose_name = "Fonction"
        verbose_name_plural = "Fonctions"

    def __str__(self):
        return self.description