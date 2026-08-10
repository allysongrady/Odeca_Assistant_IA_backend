from django.db import models

class site_status(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.TextField(null=False)
    
    class Meta:
        db_table = 'site_status'
        managed = False
    
    def __str__(self):
        return self.description
