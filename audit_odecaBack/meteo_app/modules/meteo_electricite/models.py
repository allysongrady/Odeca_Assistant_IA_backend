"""
    Author: franssen <franssen@mediabox.bi>
    description: Table des infrastructures électriques
    Date: 2026-02-13
"""
from django.db import models

from localisation_app.modules.collines.models import syst_collines
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.provinces.models import syst_provinces


class MeteoElectricite(models.Model):
    id_infrastructure = models.AutoField(primary_key=True)
    code_infrastructure = models.CharField(max_length=50, null=True, blank=True)
    nom_infrastructure = models.CharField(max_length=150, null=False)
    type_infrastructure = models.CharField(max_length=50, null=False)
    source_energie = models.CharField(max_length=50, null=True, blank=True)
    capacite_mw = models.DecimalField(max_digits=10, decimal_places=3, null=True, blank=True)
    tension_kv = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    longueur_ligne_km = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    date_mise_en_service = models.DateField(null=True, blank=True)
    etat_infrastructure = models.CharField(max_length=50, null=True, blank=True)
    operateur = models.CharField(max_length=100, null=True, blank=True)
    province_id = models.ForeignKey(syst_provinces, on_delete=models.SET_NULL, null=True, blank=True, db_column='province_id')
    commune_id = models.ForeignKey(syst_communes, on_delete=models.SET_NULL, null=True, blank=True, db_column='commune_id')
    zone_id = models.ForeignKey(syst_zones, on_delete=models.SET_NULL, null=True, blank=True, db_column='zone_id')
    colline_id = models.ForeignKey(syst_collines, on_delete=models.SET_NULL, null=True, blank=True, db_column='colline_id')
    latitude = models.CharField(max_length=19, null=True, blank=True)
    longitude = models.CharField(max_length=18, null=True, blank=True)
    status = models.BooleanField(default=True, null=False)
    observations = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'meteo_electricite'
        app_label = 'meteo_app'
        managed = False

    def __str__(self):
        return f"{self.nom_infrastructure} ({self.code_infrastructure or 'N/A'})"
