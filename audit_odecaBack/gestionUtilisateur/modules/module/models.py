from django.db import models

class module(models.Model):
    module_id=models.AutoField(primary_key=True,db_column="module_id")
    module_descr = models.CharField(max_length=255, null=True, db_column="module_descr")
    path = models.CharField(max_length=255, null=True, db_column="path")
    icon = models.CharField(max_length=255, null=True, db_column="icon")
   
    class Meta:    
        db_table = 'module'
    def __str__(self):
        return self.module_descr