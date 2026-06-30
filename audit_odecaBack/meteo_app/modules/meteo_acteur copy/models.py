from django.db import models
from django.utils import timezone

from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.collines.models import syst_collines

# À adapter selon l'emplacement réel de ces modèles dans ton projet
# de météo ou d'infrastructure
# from meteo_app.modules.infra_categories.models import InfraCategory
# from meteo_app.modules.infra_types.models import InfraType


class InfraInfrastructure(models.Model):
    id = models.BigAutoField(primary_key=True)
    
    # Supposant que ce sont des clés étrangères. 
    # Si ce sont de simples entiers, remplace par models.IntegerField()
    category = models.ForeignKey(
        "InfraCategory", # Remplace par la classe ou le chemin réel
        on_delete=models.CASCADE,
        db_column="category_id",
        related_name="infrastructures",
    )
    infra_type = models.ForeignKey(
        "InfraType", # Remplace par la classe ou le chemin réel
        on_delete=models.CASCADE,
        db_column="infra_type_id",
        related_name="infrastructures",
    )
    
    name = models.CharField(max_length=255)
    
    # Zone Localisation (Même logique que ton exemple Acteur)
    province_id = models.ForeignKey(
        syst_provinces,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="province_id",
        related_name="infrastructures",
    )
    commune_id = models.ForeignKey(
        syst_communes,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="commune_id",
        related_name="infrastructures",
    )
    zone_id = models.ForeignKey(
        syst_zones,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="zone_id",
        related_name="infrastructures",
    )
    colline_id = models.ForeignKey(
        syst_collines,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="colline_id",
        related_name="infrastructures",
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
        
        # Traduction des contraintes et index du script SQL
       
    def __str__(self):
        return self.name