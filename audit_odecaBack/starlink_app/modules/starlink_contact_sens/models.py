from django.db import models


class starlink_contact_sens(models.Model):
    id = models.SmallAutoField(primary_key=True)
    description = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        db_table = 'starlink_contact_sens'

    def __str__(self):
        return self.description
