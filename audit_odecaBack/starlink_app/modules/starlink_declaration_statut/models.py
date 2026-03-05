from django.db import models

class StarlinkDeclarationStatut(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.TextField(null=False)
    
    class Meta:
        db_table = 'starlink_declaration_statut'
        db_table_comment = 'starlink'
        managed = False
    
    def __str__(self):
        return self.description
