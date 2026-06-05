from django.db import models
from ..starlink_client.models import StarlinkClient

class starlink_notification_consommation(models.Model):
    id= models.BigAutoField(
        primary_key=True,
        db_column='id'
    )
    type = models.CharField(max_length=255,null=True,blank=True,db_column='type')
    service_line = models.CharField(max_length=255,null=True,blank=True,db_column='service_line')
    site = models.CharField(max_length=255,null=True,blank=True,db_column='site')
    client_id = models.ForeignKey(
        StarlinkClient,
        on_delete=models.DO_NOTHING,
        null=True,
        blank=True,
        db_column='client_id',
        related_name='notification_consommations',
        db_constraint=False
    )
    code_client = models.CharField(max_length=255,null=True,blank=True,db_column='code_client')
    percentage = models.CharField(max_length=255,null=True,blank=True,db_column='percentage')
    message = models.CharField(max_length=255,null=True,blank=True,db_column='message')
    status = models.BooleanField(default=True,null=True,blank=True,db_column='status')
    
    data_usage = models.CharField(max_length=255,null=True,blank=True,db_column='data_usage')
    data_limit = models.CharField(max_length=255,null=True,blank=True,db_column='data_limit')
    startDateUtc = models.CharField(max_length=255,null=True,blank=True,db_column='startDateUtc')
    expirationDateUtc = models.CharField(max_length=255,null=True,blank=True,db_column='expirationDateUtc')

    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True, db_column='created_at')

    class Meta:
        db_table = 'starlink_notification_consommation'
        managed = False 

    def __str__(self):
        return f"{self.id} - {self.service_line}"
