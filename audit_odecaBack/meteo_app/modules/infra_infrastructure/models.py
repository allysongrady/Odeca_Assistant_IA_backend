from django.db import models
from django.utils import timezone

from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.collines.models import syst_collines
from ..meteo_infrastructure_type.models import MeteoInfrastructureType

class InfraInfrastructure(models.Model):
    id = models.BigAutoField(primary_key=True)

    category=models.IntegerField(null=True,db_column="category_id")
    infra_type = models.ForeignKey(
        MeteoInfrastructureType,
        on_delete=models.CASCADE,
        db_column="infra_type_id",
        null=True,
        blank=True
    )
    
    name = models.CharField(max_length=255)
    
    # Zone Localisation
    province_id = models.ForeignKey(
        syst_provinces,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="province_id",
    )
    commune_id = models.ForeignKey(
        syst_communes,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="commune_id",
    )
    zone_id = models.ForeignKey(
        syst_zones,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="zone_id",
    )
    colline_id = models.ForeignKey(
        syst_collines,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="colline_id",
    )
    
    # Coordonnées géographiques
    latitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    longitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    
    # Contacts
    contact_first_name = models.CharField(max_length=120, null=True, blank=True)
    contact_last_name = models.CharField(max_length=120, null=True, blank=True)
    contact_phone = models.CharField(max_length=80, null=True, blank=True)
    contact_email = models.EmailField(max_length=160, null=True, blank=True)
    
    # Provenance des données / Synchro
    source_table = models.CharField(max_length=120)
    source_pk = models.CharField(max_length=120)
    
    # Dates de suivi
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'meteo"."infra_infrastructure'  # Précise le schéma "meteo" si nécessaire, sinon juste "infra_infrastructure"
        managed = False
        verbose_name = "Infrastructure"
        verbose_name_plural = "Infrastructures"
        

    def __str__(self):
        return self.name