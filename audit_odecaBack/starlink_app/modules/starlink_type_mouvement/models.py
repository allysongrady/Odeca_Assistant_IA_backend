from django.db import models


class starlink_type_mouvement(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=255)
    code = models.CharField(max_length=50, null=True, blank=True)
    label = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = '"starlink"."starlink_type_mouvement"'
        managed = False
        ordering = ['id']

    def __str__(self):
        return self.description
