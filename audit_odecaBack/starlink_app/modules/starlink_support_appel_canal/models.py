from django.db import models

class starlink_support_appel_canal(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=255, null=True, blank=True)
    
    class Meta:
        db_table = 'starlink_support_appel_canal'
        managed = False
    
    def __str__(self):
        return self.description or f"Type Client {self.id}"