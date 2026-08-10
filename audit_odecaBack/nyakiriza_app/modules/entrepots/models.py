from django.db import models

from localisation_app.modules.collines.models import syst_collines
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.provinces.models import syst_provinces



class entrepots(models.Model):
    entrepot_id = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=150)
    province_id = models.ForeignKey(syst_provinces, null=True, db_column='province_id', blank=True, on_delete=models.SET_NULL)
    commune_id = models.ForeignKey(syst_communes, null=True, db_column='commune_id', blank=True, on_delete=models.SET_NULL)
    zone_id = models.ForeignKey(syst_zones, null=True, db_column='zone_id', blank=True, on_delete=models.SET_NULL)
    colline_id = models.ForeignKey(syst_collines, null=True, db_column='colline_id', blank=True, on_delete=models.SET_NULL)
    adresse = models.TextField(null=True, blank=True)
    latitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    longitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    responsable = models.IntegerField(null=True, blank=True)
    telephone = models.CharField(max_length=30, null=True, blank=True)
    email = models.CharField(max_length=150, null=True, blank=True)
    statut = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = '"nyakiriza"."entrepots"'
        managed = False

    def __str__(self):
        return self.nom
