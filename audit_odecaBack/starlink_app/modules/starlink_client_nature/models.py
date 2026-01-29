from django.db import models


class StarlinkClientNature(models.Model):
    id = models.SmallAutoField(primary_key=True)
    description = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'starlink_client_nature'
        verbose_name = 'Nature Client Starlink'
        verbose_name_plural = 'Natures Clients Starlink'

    def __str__(self):
        return self.description or f"Nature {self.id}"
