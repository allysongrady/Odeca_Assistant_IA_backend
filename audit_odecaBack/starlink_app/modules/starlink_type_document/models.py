from django.db import models

class StarlinkTypeDocument(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.TextField(null=False)
    
    class Meta:
        db_table = 'starlink_type_document'
        db_table_comment = 'starlink_type_document'
        managed = False
    
    def __str__(self):
        return self.description
