from django.db import models


class starlink_support_status(models.Model):
    statut_id = models.SmallAutoField(primary_key=True)
    description = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        db_table = 'starlink_support_status'

    def __str__(self):
        return f"{self.description}"
