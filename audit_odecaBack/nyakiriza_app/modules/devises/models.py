from django.db import models


class devises(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        db_table = 'devises'
        managed = False

    def __str__(self):
        return self.description or ""