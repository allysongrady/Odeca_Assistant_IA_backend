from django.db import models

class statut_projet(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.TextField(null=False)
    
    class Meta:
        db_table = 'statut_projet'
        managed = False
    
    def __str__(self):
        return self.description
