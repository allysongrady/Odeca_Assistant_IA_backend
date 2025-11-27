from django.db import models

class SystDirection(models.Model):
    direction_id = models.AutoField(primary_key=True,db_column="direction_id")
    direction_nom = models.CharField(max_length=255,null=False,db_column="direction_nom")

    class Meta:
        db_table = 'syst_direction'
        verbose_name = "Direction"
        verbose_name_plural = "Directions"

    def __str__(self):
        return self.direction_nom
