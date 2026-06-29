from django.db import models
from ..bailleur.models import bailleur
from ..site_status.models import site_status
from starlink_app.modules.starlink_client.models import StarlinkClient

class project(models.Model):
    id = models.AutoField(primary_key=True)
    client_id = models.ForeignKey(StarlinkClient, on_delete=models.SET_NULL, null=True, blank=True, db_column="client_id")
    bailleur_id = models.ForeignKey(bailleur,on_delete=models.SET_NULL,null=True,blank=True,db_column="bailleur_id")
    code = models.CharField(max_length=200, db_column="code")
    name = models.CharField(max_length=200, db_column="name")
    description = models.TextField(null=True, blank=True, db_column="description")
    statut_id = models.ForeignKey(site_status,on_delete=models.SET_NULL,null=True,blank=True,db_column="statut_id")
    start_date = models.DateField(null=True, blank=True, db_column="start_date")
    end_date = models.DateField(null=True, blank=True, db_column="end_date")
    target_sites = models.IntegerField(default=0, db_column="target_sites")
    target_starlink_kits = models.IntegerField(default=0, db_column="target_starlink_kits")
    target_qos_routers = models.IntegerField(default=0, db_column="target_qos_routers")
    budget_amount = models.DecimalField(
        max_digits=18,
        decimal_places=2,
        null=True,
        blank=True,
        db_column="budget_amount"
    )
    budget_currency = models.IntegerField(default=1, db_column="budget_currency")
    created_at = models.DateTimeField(auto_now_add=True, db_column="created_at")
    updated_at = models.DateTimeField(auto_now=True, db_column="updated_at")

    class Meta:
        db_table = "project"


    def __str__(self):
        return f"{self.code} - {self.name}"
