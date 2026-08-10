from django.db import models

class type_bailleur(models.Model):
    id = models.AutoField(primary_key=True)
    # description = models.TextField(null=False)
    code = models.CharField(max_length=200,null=True, blank=True, db_column="code")
    name = models.CharField(max_length=200,null=True, blank=True, db_column="name")
    
    class Meta:
        db_table = 'type_bailleur'
        managed = False
    
    def __str__(self):
        return self.name
