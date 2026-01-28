from django.db import models
from starlink_app.modules.starlink_echeance.models import starlink_echeance
from starlink_app.modules.starlink_type_notification.models import starlink_type_notification

class starlink_notification_request(models.Model):
    id = models.AutoField(primary_key=True)
    echeance_id = models.ForeignKey(starlink_echeance, on_delete=models.SET_NULL, blank=True, null=True, db_column='echeance_id')
    type_notification_id = models.ForeignKey(starlink_type_notification, on_delete=models.SET_NULL, blank=True, null=True, db_column='type_notification_id')
    date_insertion = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    user_id=models.IntegerField(null=True,db_column="user_id")
    class Meta:
        db_table = 'starlink.starlink_notification_request'
        ordering = ['-date_insertion']

    def __str__(self):
        return f"Notification Request {self.id}"
