from django.db import models
class module(models.Model):
    MODULE_ID=models.AutoField(primary_key=True,db_column="MODULE_ID")
    MODULE_DESCR = models.CharField(max_length=255, null=True, db_column="MODULE_DESCR")
    PATH = models.CharField(max_length=255, null=True, db_column="PATH")
    ICON = models.CharField(max_length=255, null=True, db_column="ICON")
   
    class Meta:    
        db_table = 'module'
    def __str__(self):
        return self.MODULE_DESCR