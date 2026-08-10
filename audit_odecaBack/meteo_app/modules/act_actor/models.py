from django.db import models
from django.utils import timezone

from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.collines.models import syst_collines

# Si ces modèles existent, remplace par tes imports réels, sinon garde IntegerField
# from meteo_app.modules.meteo_type_acteur.models import MeteoTypeActeur


class act_actor(models.Model):
    # Clé primaire correspondante à bigint
    id = models.BigAutoField(primary_key=True)
    
    # Catégories et types (ajustés selon le script SQL)
    category_id = models.IntegerField(db_column="category_id")
    actor_type_id = models.IntegerField(db_column="actor_type_id")
    
    code = models.CharField(max_length=120, null=True, blank=True)
    full_name = models.CharField(max_length=255)
    first_name = models.CharField(max_length=120, null=True, blank=True)
    last_name = models.CharField(max_length=120, null=True, blank=True)
    
    status = models.CharField(max_length=20, default='ACTIVE')

    # Zone Localisation Géographique (Foreign Keys)
    province_id = models.ForeignKey(
        syst_provinces,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="province_id",
        db_index=True,
    )
    commune_id = models.ForeignKey(
        syst_communes,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="commune_id",
        db_index=True,
    )
    zone_id = models.ForeignKey(
        syst_zones,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="zone_id",
        db_index=True,
    )
    colline_id = models.ForeignKey(
        syst_collines,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="colline_id",
        db_index=True,
    )
    
    # Coordonnées GPS précises (numeric(10,7))
    latitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    longitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    
    # Contacts
    phone1 = models.CharField(max_length=80, null=True, blank=True)
    phone2 = models.CharField(max_length=80, null=True, blank=True)
    email = models.EmailField(max_length=160, null=True, blank=True)
    
    # Origine / Traçabilité des données
    source_table = models.CharField(max_length=120)
    source_pk = models.CharField(max_length=120)
    
    # Horodatages (Timestamps)
    created_at = models.DateTimeField(default=timezone.now, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'meteo"."act_actor'  # Inclusion du schéma 'meteo'
        managed = False
        verbose_name = "Acteur"
        verbose_name_plural = "Acteurs"

    def __str__(self):
        return self.full_name