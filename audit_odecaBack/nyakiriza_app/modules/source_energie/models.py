from django.db import models

class source_energie(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.TextField(null=False)
    
    class Meta:
        db_table = 'source_energie'
        managed = False
    
    def __str__(self):
        return self.description
