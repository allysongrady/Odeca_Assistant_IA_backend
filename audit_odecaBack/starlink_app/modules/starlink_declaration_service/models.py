from django.db import models

class StarlinkDeclarationService(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=20, null=False, unique=True)

    class Meta:
        db_table = 'starlink_declaration_service'
        db_table_comment = 'starlink'
        managed = False

    def __str__(self):
        return self.description
