from django.db import models
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from starlink_app.modules.starlink_survey_obstacle_trouve.models import starlink_survey_obstacle_trouve
from starlink_app.modules.starlink_survey_json.models import starlink_survey_json
from starlink_app.modules.starlink_survey_emplacement_kit.models import starlink_survey_emplacement_kit
from starlink_app.modules.starlink_survey_travaux_requis.models import starlink_survey_travaux_requis
from starlink_app.modules.starlink_survey_raison_migration_starlink.models import starlink_survey_raison_migration_starlink
from starlink_app.modules.starlink_survey_fournisseur_acces_internet.models import starlink_survey_fournisseur_acces_internet
from starlink_app.modules.starlink_survey_technologie_utilise.models import starlink_survey_technologie_utilise

from localisation_app.modules.provinces.models import syst_provinces_old
from localisation_app.modules.communes.models import syst_communes_old
from localisation_app.modules.zones.models import syst_zones_old
from localisation_app.modules.collines.models import syst_collines_old


class starlink_survey(models.Model):
    survey_id = models.BigAutoField(primary_key=True)
    date_survey=models.DateField(null=True, blank=True)
    nom_client=models.CharField(max_length=255, null=True, blank=True)
    code_client=models.CharField(max_length=255, null=True, blank=True)
    site=models.CharField(max_length=255, null=True, blank=True)
    adresse_site=models.CharField(max_length=255, null=True, blank=True)
    personne_contact=models.CharField(max_length=255, null=True, blank=True)
    telephone=models.CharField(max_length=255, null=True, blank=True)
    adresse_email=models.CharField(max_length=255, null=True, blank=True)
    heure_arrive=models.TimeField(null=True, blank=True)
    heure_debut=models.TimeField(null=True, blank=True)
    heure_fin=models.TimeField(null=True, blank=True)
    heure_depart=models.TimeField(null=True, blank=True)

    latitude=models.CharField(max_length=255, null=True, blank=True)
    longitude=models.CharField(max_length=255, null=True, blank=True)

    visibilite_id=models.IntegerField(null=True, blank=True)
    travail_id=models.IntegerField(null=True, blank=True)
    
    province_id=models.ForeignKey(syst_provinces_old, on_delete=models.CASCADE, blank=True, null=True, db_column='province_id')
    commune_id=models.ForeignKey(syst_communes_old, on_delete=models.CASCADE, blank=True, null=True, db_column='commune_id')
    zone_id=models.ForeignKey(syst_zones_old, on_delete=models.CASCADE, blank=True, null=True, db_column='zone_id')
    colline_id=models.ForeignKey(syst_collines_old, on_delete=models.CASCADE, blank=True, null=True,db_column='colline_id')
    
    emplacement_id=models.ForeignKey(starlink_survey_emplacement_kit, on_delete=models.CASCADE, blank=True, null=True,db_column='emplacement_id')
    id_json=models.ForeignKey(starlink_survey_json, on_delete=models.CASCADE, blank=True, null=True,db_column="id_json")
    obtacle_trouve_id=models.ForeignKey(starlink_survey_obstacle_trouve, on_delete=models.CASCADE, blank=True, null=True,db_column="obtacle_trouve_id")
    travaux_id=models.ForeignKey(starlink_survey_travaux_requis, on_delete=models.CASCADE, blank=True, null=True,db_column="travaux_id")
    raison_migration_starlink_id=models.ForeignKey(starlink_survey_raison_migration_starlink, on_delete=models.CASCADE, blank=True, null=True,db_column="raison_migration_starlink_id")
    fournisseur_id=models.ForeignKey(starlink_survey_fournisseur_acces_internet, on_delete=models.CASCADE, blank=True, null=True,db_column="fournisseur_id")
    technologie_utilise_id=models.ForeignKey(starlink_survey_technologie_utilise, on_delete=models.CASCADE, blank=True, null=True,db_column="technologie_utilise_id")

    obtacle_id=models.IntegerField(null=True, blank=True)
    securite_id=models.IntegerField(null=True, blank=True)
    acces_dispose_id=models.SmallIntegerField(null=True, blank=True)

    autre_visibilite=models.TextField(null=True, blank=True)
    autre_emplacement=models.TextField(null=True, blank=True)
    autre_obtacle=models.TextField(null=True, blank=True)
    source_alimentaire=models.TextField(null=True, blank=True)
    autre_securite=models.TextField(null=True, blank=True)
    autre_travaux=models.TextField(null=True, blank=True)
    autre_technologie_utiliser=models.TextField(null=True, blank=True)
    bande_passante=models.TextField(null=True, blank=True)
    autre_migre_starlink=models.TextField(null=True, blank=True)
    autre_chemin_cable=models.TextField(null=True, blank=True)
    autre_utilisation_prive=models.TextField(null=True, blank=True)
    observation=models.TextField(null=True, blank=True)
    hauteur_approximative=models.SmallIntegerField(null=True, blank=True)
    presence_animaux=models.SmallIntegerField(null=True, blank=True)
    incident=models.SmallIntegerField(null=True, blank=True)
    connexion_actuel=models.SmallIntegerField(null=True, blank=True)
    reseau_wifi=models.SmallIntegerField(null=True, blank=True)
    ref_existe=models.SmallIntegerField(null=True, blank=True)
    is_pv_provisoire=models.SmallIntegerField(null=True, blank=True)
    chemin_cable=models.SmallIntegerField(null=True, blank=True)
    nombre_appareil=models.IntegerField(null=True, blank=True)

    deviceid=models.CharField(max_length=255, null=True, blank=True)
    reference_commande=models.CharField(max_length=255, null=True, blank=True)
    animal=models.CharField(max_length=255, null=True, blank=True)
    incident_description=models.CharField(max_length=255, null=True, blank=True)

    photo_site=models.FileField(upload_to='photos_site/', null=True, blank=True)
    path_signature=models.FileField(upload_to='photos_site/', null=True, blank=True)
    date_insertion = models.DateTimeField(auto_now_add=True)
    code_survey=models.CharField(max_length=50, null=True, blank=True)


    class Meta:
        db_table = 'starlink_survey'
        ordering = ['-date_insertion']

    def __str__(self):
        return f"Request {self.survey_id} - Client {self.nom_client}"
