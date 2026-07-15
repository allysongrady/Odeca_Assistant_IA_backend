from django.db import models


from localisation_app.modules.provinces.models import syst_provinces_old
from localisation_app.modules.communes.models import syst_communes_old
from localisation_app.modules.zones.models import syst_zones_old
from localisation_app.modules.collines.models import syst_collines_old


class sites_spidernet(models.Model):
    """
    Modèle pour les sites_spidernet
    """
    id = models.AutoField(primary_key=True, db_column="id")
    nom_client = models.CharField(max_length=255, null=True, blank=True,db_column="nom_client")
    telephone_client = models.CharField(max_length=255, null=True, blank=True,db_column="telephone_client")
    adresse_complete = models.CharField(max_length=255, null=True, blank=True,db_column="adresse_complete")
    longitude = models.DecimalField(max_digits=8, decimal_places=6, null=True, blank=True,db_column="longitude")
    latitude = models.DecimalField(max_digits=8, decimal_places=6, null=True, blank=True,db_column="latitude")
   
    # province_id=models.ForeignKey(syst_provinces_old, on_delete=models.CASCADE, blank=True, null=True, db_column='province_id')
    # commune_id=models.ForeignKey(syst_communes_old, on_delete=models.CASCADE, blank=True, null=True, db_column='commune_id')
    # zone_id=models.ForeignKey(syst_zones_old, on_delete=models.CASCADE, blank=True, null=True, db_column='zone_id')
    # colline_id=models.ForeignKey(syst_collines_old, on_delete=models.CASCADE, blank=True, null=True,db_column='colline_id')
 

    class Meta:
        db_table = 'sites_spidernet'
        managed = False  # Django ne gère pas la création/modification de la table
        verbose_name = 'Site Spidernet'
        verbose_name_plural = 'Sites Spidernet'

    def __str__(self):
        return f"Site Spidernet #{self.id} - {self.nom_client or 'Client inconnu'}"

    