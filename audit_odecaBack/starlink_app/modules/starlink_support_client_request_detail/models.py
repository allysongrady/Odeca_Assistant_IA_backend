from django.db import models
from starlink_app.modules.starlink_support_client_request.models import starlink_support_client_request
from starlink_app.modules.starlink_support_sujet_demande.models import starlink_support_sujet_demande
from starlink_app.modules.starlink_action.models import StarlinkAction
class starlink_support_client_request_detail(models.Model):
    id = models.BigAutoField(primary_key=True)
    support_request_id = models.ForeignKey(starlink_support_client_request, on_delete=models.SET_NULL, blank=True, null=True, db_column='support_request_id')
    sujet_demande_id = models.ForeignKey(starlink_support_sujet_demande, on_delete=models.SET_NULL, blank=True, null=True, db_column='sujet_demande_id')
    description = models.CharField(max_length=255, null=True, blank=True)
    action_id = models.ForeignKey(StarlinkAction, on_delete=models.SET_NULL, blank=True, null=True, db_column='action_id')

    class Meta:
        db_table = 'starlink_support_client_request_detail'
        ordering = ['-id']

    def __str__(self):
        return self.description
