from django.db import models


class ews_parameter(models.Model):
    parameter_id = models.AutoField(primary_key=True, db_column="parameter_id")
    code = models.CharField(max_length=50)
    label = models.CharField(max_length=100)
    unit = models.CharField(max_length=20, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "ews_parameter"

    def __str__(self):
        return self.label
