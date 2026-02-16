from django.db import models

class ews_severity(models.Model):
    severity_id = models.AutoField(primary_key=True, db_column="severity_id")
    code = models.CharField(max_length=30, null=True, blank=True)
    label = models.CharField(max_length=50, null=True, blank=True)
    color = models.CharField(max_length=20, null=True, blank=True)

    class Meta:
        db_table = "ews_severity"

    def __str__(self):
        return self.label
