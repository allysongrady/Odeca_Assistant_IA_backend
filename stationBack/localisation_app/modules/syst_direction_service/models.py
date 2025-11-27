from django.db import models
from localisation_app.modules.syst_direction.models import SystDirection


class SystDirectionService(models.Model):
    id_service = models.AutoField(primary_key=True,db_column="id_service")
    direction_id = models.ForeignKey(SystDirection,on_delete=models.CASCADE,db_column="direction_id",null=True,blank=True,related_name="services")
    service_nom = models.CharField(max_length=255,null=False,db_column="service_nom")

    class Meta:
        db_table = "syst_direction_service"
        verbose_name = "Service de Direction"
        verbose_name_plural = "Services de Direction"

    def __str__(self):
        return self.service_nom