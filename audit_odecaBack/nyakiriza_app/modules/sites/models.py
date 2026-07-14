from django.db import models
from nyakiriza_app.modules.project.models import project
from nyakiriza_app.modules.site_type.models import site_type
from nyakiriza_app.modules.source_energie.models import source_energie
from nyakiriza_app.modules.site_status.models import site_status
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.collines.models import syst_collines


class sites(models.Model):
    id = models.AutoField(primary_key=True, db_column='id')
    project_id = models.ForeignKey(project, on_delete=models.PROTECT, db_column='project_id', related_name='sites')
    code_site = models.CharField(max_length=100, db_column='code_site')
    nom_site = models.CharField(max_length=255, db_column='nom_site')
    type_site_id = models.ForeignKey(site_type, on_delete=models.PROTECT, db_column='type_site_id', related_name='sites')
    province_id = models.ForeignKey(syst_provinces, on_delete=models.SET_NULL, null=True, blank=True, db_column='province_id', related_name='sites')
    commune_id = models.ForeignKey(syst_communes, on_delete=models.SET_NULL, null=True, blank=True, db_column='commune_id', related_name='sites')
    zone_id = models.ForeignKey(syst_zones, on_delete=models.SET_NULL, null=True, blank=True, db_column='zone_id', related_name='sites')
    colline_id = models.ForeignKey(syst_collines, on_delete=models.SET_NULL, null=True, blank=True, db_column='colline_id', related_name='sites')
    latitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True, db_column='latitude')
    longitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True, db_column='longitude')
    source_energie_id = models.ForeignKey(source_energie, on_delete=models.SET_NULL, null=True, blank=True, db_column='source_energie_id', related_name='sites')
    responsable_site = models.CharField(max_length=255, null=True, blank=True, db_column='responsable_site')
    responsable_tel = models.CharField(max_length=50, null=True, blank=True, db_column='responsable_tel')
    nombre_utilisateurs_estimes = models.IntegerField(default=0, db_column='nombre_utilisateurs_estimes')
    statut_id = models.ForeignKey(site_status, on_delete=models.PROTECT, default=1, db_column='statut_id', related_name='sites')
    date_creation = models.DateTimeField(auto_now_add=True, db_column='date_creation')
    date_modification = models.DateTimeField(auto_now=True, db_column='date_modification')

    class Meta:
        db_table = '"nyakiriza"."sites"'
        managed = False

    def __str__(self):
        return f"{self.code_site} - {self.nom_site}"
