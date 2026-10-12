from django.db import models
from starlink_app.modules.starlink_installation_secteur_activite.models import starlink_installation_secteur_activite
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from starlink_app.modules.starlink_survey_obstacle_trouve.models import starlink_survey_obstacle_trouve
from starlink_app.modules.starlink_survey_json.models import starlink_survey_json
from starlink_app.modules.starlink_survey_emplacement_kit.models import starlink_survey_emplacement_kit
from starlink_app.modules.starlink_survey_travaux_requis.models import starlink_survey_travaux_requis
from starlink_app.modules.starlink_survey_raison_migration_starlink.models import starlink_survey_raison_migration_starlink
from starlink_app.modules.starlink_survey_fournisseur_acces_internet.models import starlink_survey_fournisseur_acces_internet
from starlink_app.modules.starlink_survey_technologie_utilise.models import starlink_survey_technologie_utilise
from starlink_app.modules.starlink_type_kit.models import StarlinkTypeKit
from starlink_app.modules.starlink_type_abonnement.models import StarlinkTypeAbonnement

from localisation_app.modules.provinces.models import syst_provinces_old
from localisation_app.modules.communes.models import syst_communes_old
from localisation_app.modules.zones.models import syst_zones_old
from localisation_app.modules.collines.models import syst_collines_old


class starlink_installation(models.Model):
    """
    Modèle pour les installations Starlink
    """
    
    # Identifiant principal (auto-généré)
    starlink_installation_id = models.BigAutoField(primary_key=True)
    
    # Dates d'installation
    date_installation = models.DateField(null=True, blank=True)
    date_heure_arrive = models.DateTimeField(null=True, blank=True)
    date_heure_debut = models.DateTimeField(null=True, blank=True)
    date_heure_fin = models.DateTimeField(null=True, blank=True)
    date_heure_depart = models.DateTimeField(null=True, blank=True)
    date_insertion = models.DateTimeField(auto_now_add=True)
    
    # Informations client
    nom_client = models.CharField(max_length=200, null=True, blank=True)
    code_client = models.CharField(max_length=50, null=True, blank=True)
    personne_contact = models.CharField(max_length=200, null=True, blank=True)
    telephone = models.CharField(max_length=50, null=True, blank=True)
    adresse_email = models.CharField(max_length=200, null=True, blank=True)
    
    # Localisation
    site = models.CharField(max_length=100, null=True, blank=True)
    adresse_site = models.CharField(max_length=200, null=True, blank=True)
    latitude = models.CharField(max_length=200, null=True, blank=True)
    longitude = models.CharField(max_length=200, null=True, blank=True)
    
    province_id=models.ForeignKey(syst_provinces_old, on_delete=models.CASCADE, blank=True, null=True, db_column='province_id')
    commune_id=models.ForeignKey(syst_communes_old, on_delete=models.CASCADE, blank=True, null=True, db_column='commune_id')
    zone_id=models.ForeignKey(syst_zones_old, on_delete=models.CASCADE, blank=True, null=True, db_column='zone_id')
    colline_id=models.ForeignKey(syst_collines_old, on_delete=models.CASCADE, blank=True, null=True,db_column='colline_id')
    # emplacement_id=models.ForeignKey(starlink_survey_emplacement_kit, on_delete=models.CASCADE, blank=True, null=True,db_column='emplacement_id')
    # id_json=models.ForeignKey(starlink_survey_json, on_delete=models.CASCADE, blank=True, null=True,db_column="id_json")
    # obtacle_trouve_id=models.ForeignKey(starlink_survey_obstacle_trouve, on_delete=models.CASCADE, blank=True, null=True,db_column="obtacle_trouve_id")
    # travaux_id=models.ForeignKey(starlink_survey_travaux_requis, on_delete=models.CASCADE, blank=True, null=True,db_column="travaux_id")
    # raison_migration_starlink_id=models.ForeignKey(starlink_survey_raison_migration_starlink, on_delete=models.CASCADE, blank=True, null=True,db_column="raison_migration_starlink_id")
    # fournisseur_id=models.ForeignKey(starlink_survey_fournisseur_acces_internet, on_delete=models.CASCADE, blank=True, null=True,db_column="fournisseur_id")
    # technologie_utilise_id=models.ForeignKey(starlink_survey_technologie_utilise, on_delete=models.CASCADE, blank=True, null=True,db_column="technologie_utilise_id")

   
    
    # Kit et équipement
    type_kit_id=models.ForeignKey(StarlinkTypeKit, on_delete=models.CASCADE, blank=True, null=True, db_column='type_kit_id')
    type_abonnement_id=models.ForeignKey(StarlinkTypeAbonnement, on_delete=models.CASCADE, blank=True, null=True, db_column='type_abonnement_id')
    numero_kit = models.CharField(max_length=50, null=True, blank=True)
    installation_kit_id = models.IntegerField(null=True, blank=True)
    abonnement_id = models.SmallIntegerField(null=True, blank=True)
    
    # Installation
    coordonne_releve_id = models.SmallIntegerField(null=True, blank=True)
    installation_avec_support = models.SmallIntegerField(null=True, blank=True)
    id_installation_support_type = models.SmallIntegerField(null=True, blank=True)
    chemin_cable = models.SmallIntegerField(null=True, blank=True)
    autre_chemin_cable = models.TextField(null=True, blank=True)
    emplacement_valide_avec_client = models.BooleanField(null=True, blank=True)
    
    # Problèmes et solutions
    probleme = models.CharField(max_length=200, null=True, blank=True)
    probleme_id = models.SmallIntegerField(null=True, blank=True)
    solution = models.CharField(max_length=200, null=True, blank=True)
    
    # Situation
    situation = models.SmallIntegerField(null=True, blank=True)
    autre_situation = models.TextField(null=True, blank=True)
    etat_installation_id = models.SmallIntegerField(null=True, blank=True)
    autre_raison_installation = models.TextField(null=True, blank=True)
    autre_equipement = models.TextField(null=True, blank=True)
    element_restant = models.CharField(max_length=200, null=True, blank=True)
    remarque_id = models.SmallIntegerField(null=True, blank=True)
    autre_remarque = models.TextField(null=True, blank=True)
    
    # Signatures et représentants
    nom_representant = models.CharField(max_length=200, null=True, blank=True)
    fonction_representant = models.CharField(max_length=200, null=True, blank=True)
    signature_representant = models.CharField(max_length=200, null=True, blank=True)
    
    # Fichiers et photos
    # path_photo = models.CharField(max_length=200, null=True, blank=True)
    path_photo=models.ImageField(upload_to='path_photo/', null=True, blank=True, db_column='path_photo')
    # path_signature = models.CharField(max_length=200, null=True, blank=True)
    path_signature=models.ImageField(upload_to='path_signature/', null=True, blank=True, db_column='path_signature')
    path_kit_installe = models.ImageField(
        upload_to='path_kit_installe/',
        null=True,
        blank=True,
        db_column='path_kit_installe',
    )
    facture_kit = models.CharField(max_length=200, null=True, blank=True)
    
    # Références et métadonnées
    reference_demande = models.CharField(max_length=200, null=True, blank=True)
    reference_existe = models.SmallIntegerField(default=0, null=True, blank=True)
    id_json = models.IntegerField(null=True, blank=True)
    device = models.CharField(max_length=200, null=True, blank=True)
    is_pv = models.SmallIntegerField(default=0)
    
    # Achat
    achat_chez_qui = models.SmallIntegerField(null=True, blank=True)
    autre_achat_chezqui = models.TextField(null=True, blank=True)
    
    # Secteur d'activité
    id_secteur_activite = models.ForeignKey(starlink_installation_secteur_activite, on_delete=models.SET_NULL, null=True, blank=True, db_column='id_secteur_activite')
    autre_secteur_activite = models.CharField(max_length=100, null=True, blank=True)
    code_survey = models.CharField(max_length=50, null=True, blank=True)
    
    # Niveau signal
    niveau_signale = models.SmallIntegerField(null=True, blank=True)

    class Meta:
        db_table = 'starlink_installation'
        managed = False  # Django ne gère pas la création/modification de la table
        verbose_name = 'Installation Starlink'
        verbose_name_plural = 'Installations Starlink'

    def __str__(self):
        return f"Installation Starlink #{self.starlink_installation_id} - {self.nom_client or 'Client inconnu'}"


    