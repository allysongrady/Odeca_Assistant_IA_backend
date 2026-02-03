from django.db import models
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from starlink_app.modules.starlink_client.models import StarlinkClient
from starlink_app.modules.starlink_support_appel_canal.models import starlink_support_appel_canal
from starlink_app.modules.starlink_canaux.models import StarlinkCanaux

class starlink_survey(models.Model):
    survey_id = models.BigAutoField(primary_key=True)
    date_survey=models.DateField(null=True, blank=True)
    nom_client=models.CharField(max_length=255, null=True, blank=True)
    code_client=models.CharField(max_length=50, null=True, blank=True)
    site=models.CharField(max_length=100, null=True, blank=True)
    adresse_site=models.CharField(max_length=200, null=True, blank=True)
    personne_contact=models.CharField(max_length=200, null=True, blank=True)
    telephone=models.CharField(max_length=200, null=True, blank=True)
    adresse_email=models.CharField(max_length=200, null=True, blank=True)
    heure_arrive=models.TimeField(null=True, blank=True)
    heure_debut=models.TimeField(null=True, blank=True)
    heure_fin=models.TimeField(null=True, blank=True)
    heure_depart=models.TimeField(null=True, blank=True)

    latitude=models.CharField(max_length=200, null=True, blank=True)
    longitude=models.CharField(max_length=200, null=True, blank=True)

    visibilite_id=models.IntegerField(null=True, blank=True)
    travail_id=models.IntegerField(null=True, blank=True)
    province_id=models.IntegerField(null=True, blank=True)
    commune_id=models.IntegerField(null=True, blank=True)
    zone_id=models.IntegerField(null=True, blank=True)
    colline_id=models.IntegerField(null=True, blank=True)
    obtacle_id=models.IntegerField(null=True, blank=True)
    obtacle_trouve_id=models.IntegerField(null=True, blank=True)
    emplacement_id=models.IntegerField(null=True, blank=True)
    securite_id=models.IntegerField(null=True, blank=True)
    travaux_id=models.IntegerField(null=True, blank=True)
    id_json=models.IntegerField(null=True, blank=True)
    acces_dispose_id=models.SmallIntegerField(null=True, blank=True)
    fournisseur_id=models.SmallIntegerField(null=True, blank=True)
    technologie_utilise_id=models.SmallIntegerField(null=True, blank=True)
    raison_migration_starlink_id=models.SmallIntegerField(null=True, blank=True)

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
    reference_commande=models.CharField(max_length=200, null=True, blank=True)
    animal=models.CharField(max_length=50, null=True, blank=True)
    incident_description=models.CharField(max_length=100, null=True, blank=True)

    photo_site=models.FileField(upload_to='photos_site/', null=True, blank=True)
    path_signature=models.FileField(upload_to='photos_site/', null=True, blank=True)
    date_insertion = models.DateTimeField(auto_now_add=True)



    class Meta:
        db_table = 'starlink_survey'
        ordering = ['-date_insertion']

    def __str__(self):
        return f"Request {self.survey_id} - Client {self.nom_client}"
