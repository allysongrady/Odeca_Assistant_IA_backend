from django.db import models

from starlink_app.modules.starlink_gestionnaires.models import StarlinkGestionnaires
from ..starlink_type_kit.models import StarlinkTypeKit
from ..starlink_type_abonnement.models import StarlinkTypeAbonnement
from ..starlink_client.models import StarlinkClient

class StarlinkClientKitAbonnement(models.Model):
    id = models.AutoField(primary_key=True)
    code_client = models.CharField(max_length=255, blank=True, null=True)
    service_line = models.CharField(max_length=255, blank=True, null=True)
    site = models.CharField(max_length=255, blank=True, null=True)
    type_kit = models.ForeignKey(StarlinkTypeKit, on_delete=models.CASCADE, blank=True, null=True, db_column='type_kit_id')
    type_abonnement = models.ForeignKey(StarlinkTypeAbonnement, on_delete=models.CASCADE, blank=True, null=True, db_column='type_abonnement_id')
    client_id = models.ForeignKey(StarlinkClient, on_delete=models.CASCADE, blank=True, null=True, db_column='client_id', related_name='abonnements')
    statut = models.SmallIntegerField(default=1)  # 1: Actif, 0: Inactif
    statut_abonnement = models.SmallIntegerField(default=1,db_column="statut_abonnement")  # 1: Payer en avance, 2: SPonsor
    periode = models.DateField(blank=True, null=True, db_column="periode")

    date_insertion = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    # is_spidernet = models.SmallIntegerField(default=0)  # 1: Oui, 0: Non
    gestionnaire_id = models.ForeignKey(StarlinkGestionnaires, on_delete=models.CASCADE, blank=True, null=True, db_column='gestionnaire_id')
    kit_number = models.CharField(max_length=100, blank=True, null=True)
    device_id = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        db_table = 'starlink_client_kit_abonnement'

    def __str__(self):
        return f"{self.code_client} - {self.site}" if self.code_client and self.site else f"Client Kit {self.id}"

# results.servicePlan.usageLimitGB
