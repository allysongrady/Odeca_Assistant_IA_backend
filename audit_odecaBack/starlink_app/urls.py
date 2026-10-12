from django.urls import path, include
from rest_framework import routers
from starlink_app.modules.starlink_contact_sens.views import StarlinkContactSensAPIView
from starlink_app.modules.starlink_installation_equipement_kit.views import starlink_installation_equipement_kitAPIView
from starlink_app.modules.starlink_installation_raison_instalation_partielle.views import starlink_installation_raison_instalation_partielleAPIView
from starlink_app.modules.starlink_installation_raisons_insta_partielle.views import StarlinkInstallationRaisonsInstaPartielleAPIView
from starlink_app.modules.starlink_notification_consommation.views import starlink_notification_consommationAPIView
from starlink_app.modules.starlink_installation_secteur_activite.views import StarlinkInstallationSecteurActiviteAPIView
from starlink_app.modules.starlink_survey_utilisation_prevue.views import starlink_survey_utilisation_prevueAPIView
from starlink_app.modules.starlink_maintenance_json.views import starlink_maintenance_json_insert
from starlink_app.modules.starlink_installation.views import starlink_installationAPIView
from starlink_app.modules.starlink_installation_niveau_signal.views import StarlinkInstallationNiveauSignalAPIView
from starlink_app.modules.starlink_installation_equipement.views import StarlinkInstallationEquipementAPIView
from starlink_app.modules.starlink_gestionnaires.views import StarlinkGestionnairesAPIView
from starlink_app.modules.starlink_installation_json.views import starlink_installation_jsonAPIView, starlink_installation_json_insert, traitement_starlink_installation_auto
from starlink_app.modules.starlink_proforma_extension.views import StarlinkProformaExtensionAPIView
from starlink_app.modules.starlink_proforma_autre_frais.views import StarlinkProformaAutreFraisAPIView
from starlink_app.modules.starlink_extension_materiels.views import StarlinkExtensionMaterielsAPIView
from starlink_app.modules.starlink_autre_frais.views import StarlinkAutreFraisAPIView
from .views.send_mail_user import SendEmailView

from starlink_app.modules.starlink_echeance.views import StarlinkEcheanceAPIView
from starlink_app.modules.starlink_kit_contenu_box.views import starlink_kit_contenu_boxAPIView
from starlink_app.modules.starlink_contrat.views import starlink_contratAPIView
from starlink_app.modules.starlink_support_client_request_detail.views import starlink_support_client_request_detailAPIView
from starlink_app.modules.starlink_support_client_request.views import starlink_support_client_requestAPIView
from starlink_app.modules.starlink_support_sujet_demande.views import starlink_support_sujet_demandeAPIView
from starlink_app.modules.starlink_support_client_request.views import starlink_support_client_requestAPIView
from starlink_app.modules.starlink_support_appel_canal.views import starlink_support_appel_canalAPIView
from starlink_app.modules.starlink_client_nature.views import StarlinkClientNatureAPIView
from starlink_app.modules.starlink_abonnement_paiement.views import *
from starlink_app.modules.starlink_statut_validation_paiement.views import StarlinkStatutValidationPaiementAPIView
from starlink_app.modules.starlink_historique_paiement.views import StarlinkHistoriquePaiementViewSet
from starlink_app.modules.starlink_type_notification.views import starlink_type_notificationAPIView
from starlink_app.modules.starlink_notification_request.views import starlink_notification_requestAPIView
from starlink_app.modules.starlink_achivage_type_document.views import starlink_achivage_type_documentAPIView
from starlink_app.modules.starlink_archivage.views import starlink_archivageAPIView
from starlink_app.modules.starlink_type_document.views import StarlinkTypeDocumentAPIView


from .modules.starlink_type_client.views import StarlinkTypeClientAPIView
from .modules.starlink_client.views import *
from .modules.starlink_conversion_prospect.views import StarlinkConversionProspectAPIView
from .modules.starlink_notification.views import *
from .modules.type_client.views import TypeClientAPIView
from .modules.statut_contact_client.views import StatutContactClientAPIView
from .modules.contact_client.views import ContactClientAPIView
from .modules.historique_contact_client.views import HistoriqueContactClientAPIView
from .modules.contact_client_json.views import ContactClientJsonAPIView
from .modules.starlink_type_kit.views import StarlinkTypeKitAPIView
from .modules.starlink_type_abonnement.views import StarlinkTypeAbonnementAPIView
from .modules.starlink_client_kit_abonnement.views import StarlinkClientKitAbonnementAPIView
from .modules.starlink_client_nature.views import StarlinkClientNatureAPIView
from .views.starlink_usage_view import StarlinkUsageAPIView
from .views.api_index_view import APIIndexView
from .views.starlink_usage_viewset import StarlinkUsageViewSet
from .views.health_check_view import StarlinkHealthCheckView
from .views.simple_debug_view import SimpleDebugView
from .views.minimal_debug import minimal_debug_view, ultra_minimal_view
from .views.safe_usage_view import SafeStarlinkUsageView
# from .views.test_auth_view import TestStarlinkAuthView  # Fichier manquant
from .modules.starlink.api.views import *
from .modules.starlink_action.views import StarlinkActionAPIView
from .modules.starlink_canaux.views import StarlinkCanauxAPIView
from .modules.starlink_survey_type_utilisation.views import starlink_survey_type_utilisationAPIView
from .modules.starlink_survey_travaux_requis.views import starlink_survey_travaux_requisAPIView
from .modules.starlink_survey_raison_migration_starlink.views import starlink_survey_raison_migration_starlinkAPIView
from .modules.starlink_survey_obstacle_trouve.views import starlink_survey_obstacle_trouveAPIView
from .modules.starlink_survey_fournisseur_acces_internet.views import starlink_survey_fournisseur_acces_internetAPIView
from .modules.starlink_survey_emplacement_kit.views import starlink_survey_emplacement_kitAPIView
from .modules.starlink_messagerie.views import StarlinkMessagerieViewSet, StarlinkMessagerieCiblesViewSet
from .modules.starlink_survey.views import starlink_surveyAPIView
from .modules.starlink_survey_json.views import *
from .modules.starlink_survey_images.views import starlink_survey_imagesAPIView
from .modules.starlink_survey_techniciens.views import starlink_survey_techniciensAPIView
from .modules.starlink_survey_technologie_utilise.views import starlink_survey_technologie_utiliseAPIView
from .modules.starlink_proforma_client.views import StarlinkProformaClientViewSet
from .modules.starlink_proforma_kit.views import StarlinkProformaKitViewSet
from .modules.starlink_proforma_abonnement.views import StarlinkProformaAbonnementViewSet
from .modules.starlink_proforma_accessoire.views import StarlinkProformaAccessoireViewSet
from .modules.starlink_declaration_type.views import StarlinkDeclarationTypeAPIView
from .modules.starlink_declaration_categorie.views import StarlinkDeclarationCategorieAPIView
from .modules.starlink_declaration_statut.views import StarlinkDeclarationStatutAPIView
from .modules.starlink_declaration.views import *
from .modules.starlink_declaration_reponse.views import StarlinkDeclarationReponseAPIView
from .modules.starlink_declaration_service.views import StarlinkDeclarationServiceAPIView
from .modules.starlink_declaration_images.views import StarlinkDeclarationImagesAPIView
from .modules.starlink_declaration_sites.views import StarlinkDeclarationSitesAPIView
from .modules.starlink_declaration_historique.views import StarlinkDeclarationHistoriqueAPIView, rapport_declarations_cloturees_par_jour_agent
from .modules.starlink_installation_image_kit.views import starlink_installation_image_kitAPIView
from .modules.starlink_installation_technicien.views import starlink_installation_technicienAPIView
from .modules.starlink_installation_validation_kit.views import starlink_installation_validation_kitAPIView
from .modules.starlink_installation_validation.views import starlink_installation_validationAPIView
from .modules.starlink_programme_mission_terrain.views import StarlinkProgrammeMissionTerrainAPIView
from .modules.starlink_ancien_client_spidernet_frauduleux.views import StarlinkAncienClientSpidernetFrauduleuxAPIView
from .modules.starlink_notification_client_proforma.views import StarinkNotificationClientProformaView, StarinkNotificationClientProformaListView
from .modules.starlink_ticket_categorie.views import *
from .modules.starlink_ticket_priorite.views import starlink_ticket_prioriteAPIView
from .modules.starlink_ticket_incident_nature.views import starlink_ticket_incident_natureAPIView
from .modules.starlink_ticket_type_probleme.views import starlink_ticket_type_problemeAPIView
from .modules.starlink_ticket_zone_impactee.views import starlink_ticket_zone_impacteeAPIView
from .modules.starlink_ticket_impact_activite.views import starlink_ticket_impact_activiteAPIView
from .modules.starlink_ticket_activite_impactee.views import starlink_ticket_activite_impacteeAPIView
from .modules.starlink_ticket_verification_client.views import starlink_ticket_verification_clientAPIView
from .modules.starlink_ticket_type_intervention.views import starlink_ticket_type_interventionAPIView
from .modules.starlink_ticket_but_intervention.views import starlink_ticket_but_interventionAPIView
from .modules.starlink_ticket_contrainte_intervention.views import starlink_ticket_contrainte_interventionAPIView
from .modules.starlink_ticket_type_demande_package.views import starlink_ticket_type_demande_packageAPIView
from .modules.starlink_facture_type.views import *
from .modules.starlink_facture_statut.views import *
from .modules.starlink_facture.views import *
from .modules.starlink_facture_kit.views import starlink_facture_kitAPIView
from .modules.starlink_facture_extension.views import starlink_facture_extensionAPIView
from .modules.starlink_facture_autre_frais.views import starlink_facture_autre_fraisAPIView
from .modules.starlink_facture_accessoire.views import starlink_facture_accessoireAPIView
from .modules.starlink_facture_abonnement.views import starlink_facture_abonnementAPIView
from .modules.starlink_facture_echeance.views import StarLinkFactureEcheanceAPIView
from .modules.historique_consommation.views import *
from starlink_app.modules.starlink_installation_raison_migration.views import StarlinkInstallationRaisonMigrationAPIView
from starlink_app.modules.starlink_audit_log.views import AuditLogViewSet
from starlink_app.modules.starlink_faq_type_question.views import StarlinkFaqTypeQuestionAPIView
from starlink_app.modules.starlink_faq_infos.views import StarlinkFaqInfosAPIView
from starlink_app.modules.starlink_contrat_documents.views import *
from starlink_app.modules.starlink_contrat_kits.views import starlink_contrat_kitsAPIView
from starlink_app.modules.sites_spidernet.views import sites_spidernetAPIView
from starlink_app.modules.starlink_type_canal.views import *
from starlink_app.modules.starlink_type_mouvement.views import starlink_type_mouvementAPIView
from starlink_app.modules.starlink_type_recouvrement.views import StarlinkTypeRecouvrementAPIView
from starlink_app.modules.starlink_recouvrement.views import StarlinkRecouvrementAPIView,cron_fonction_recouvrement,get_starlink_recouvrement_historique

from starlink_app.modules.starlink.starlink_api import *

#===================OCTOBER FIRST==========================
from starlink_app.modules.oktober_first import *
#===================OCTOBER FIRST==========================

router = routers.DefaultRouter()
router.register("starlink_installation_equipement_kit", starlink_installation_equipement_kitAPIView)
router.register("starlink_installation_raison_instalation_partielle",starlink_installation_raison_instalation_partielleAPIView)
router.register( "starlink_installation_raisons_insta_partielle",
    StarlinkInstallationRaisonsInstaPartielleAPIView)
router.register("starlink_installation_raison_migration", StarlinkInstallationRaisonMigrationAPIView)
router.register("starlink_archivage", starlink_archivageAPIView)
router.register("starlink_notification_consommation", starlink_notification_consommationAPIView)
router.register("starlink_achivage_type_document", starlink_achivage_type_documentAPIView)
router.register("starlink_survey_technologie_utilise", starlink_survey_technologie_utiliseAPIView)
router.register("starlink_survey_techniciens", starlink_survey_techniciensAPIView)
router.register("starlink_survey_images", starlink_survey_imagesAPIView)
router.register("starlink_survey", starlink_surveyAPIView)
router.register("starlink_survey_json", starlink_survey_jsonAPIView)
router.register("starlink_survey_emplacement_kit", starlink_survey_emplacement_kitAPIView)
router.register("starlink_survey_raison_migration_starlink", starlink_survey_raison_migration_starlinkAPIView)
router.register("starlink_survey_obstacle_trouve", starlink_survey_obstacle_trouveAPIView)
router.register("starlink_survey_fournisseur_acces_internet", starlink_survey_fournisseur_acces_internetAPIView)
router.register("starlink_survey_travaux_requis", starlink_survey_travaux_requisAPIView)
router.register("starlink_survey_type_utilisation", starlink_survey_type_utilisationAPIView)
router.register("starlink_echeance", StarlinkEcheanceAPIView)
router.register("starlink_abonnement_paiement", StarlinkAbonnementPaiementAPIView)
router.register("starlink_statut_validation_paiement", StarlinkStatutValidationPaiementAPIView)
router.register("starlink_historique_paiement", StarlinkHistoriquePaiementViewSet)
router.register("starlink_type_client", StarlinkTypeClientAPIView)
router.register("starlink_client", StarlinkClientAPIView)
router.register("starlink_conversion_prospect", StarlinkConversionProspectAPIView, basename="starlink_conversion_prospect")
router.register("starlink_type_document", StarlinkTypeDocumentAPIView)
router.register("starlink_notification_10_jr_avant", starlink_notification_10_jr_avantAPIView)
router.register("starlink_contrat_documents", starlink_contrat_documentsAPIView)
router.register("starlink_contrat_kits", starlink_contrat_kitsAPIView)

router.register("starlink_notification_13_jr_apres", starlink_notification_13_jr_apresAPIView)
router.register("starlink_notification_5_jr_avant", starlink_notification_5_jr_avantAPIView)
router.register("starlink_facture_type", starlink_facture_typeAPIView)
router.register("starlink_facture_statut", starlink_facture_statutAPIView)
router.register("starlink_facture", starlink_factureAPIView)
router.register("starlink_facture_kit", starlink_facture_kitAPIView)
router.register("starlink_facture_extension", starlink_facture_extensionAPIView)
router.register("starlink_facture_autre_frais", starlink_facture_autre_fraisAPIView)
router.register("starlink_facture_accessoire", starlink_facture_accessoireAPIView)
router.register("starlink_facture_abonnement", starlink_facture_abonnementAPIView)
router.register("starlink_facture_echeance", StarLinkFactureEcheanceAPIView)

router.register("starlink_type_canal", starlink_type_canalAPIView)
router.register("starlink_type_mouvement", starlink_type_mouvementAPIView)
router.register("type_client", TypeClientAPIView)
router.register("starlink_contrat", starlink_contratAPIView)
router.register("starlink_kit_contenu_box", starlink_kit_contenu_boxAPIView)
router.register("statut_contact_client",StatutContactClientAPIView)
router.register("contact_client", ContactClientAPIView, basename="contact_client")
router.register("historique_contact_client", HistoriqueContactClientAPIView, basename="historique_contact_client")
router.register("contact_client_json",ContactClientJsonAPIView)
router.register("starlink_type_kit", StarlinkTypeKitAPIView)
router.register("starlink_type_abonnement", StarlinkTypeAbonnementAPIView)
router.register("starlink_client_kit_abonnement", StarlinkClientKitAbonnementAPIView)
router.register("starlink_client_nature", StarlinkClientNatureAPIView)
router.register("starlink_notification_request", starlink_notification_requestAPIView)
router.register("starlink_type_notification", starlink_type_notificationAPIView)
router.register("starlink_ticket_categorie", starlink_ticket_categorieAPIView)
router.register("starlink_ticket_priorite", starlink_ticket_prioriteAPIView)
router.register("starlink_ticket_incident_nature", starlink_ticket_incident_natureAPIView)
router.register("starlink_ticket_type_probleme", starlink_ticket_type_problemeAPIView)
router.register("starlink_ticket_zone_impactee", starlink_ticket_zone_impacteeAPIView)
router.register("starlink_ticket_impact_activite", starlink_ticket_impact_activiteAPIView)
router.register("starlink_ticket_activite_impactee", starlink_ticket_activite_impacteeAPIView)
router.register("starlink_ticket_verification_client", starlink_ticket_verification_clientAPIView)
router.register("starlink_ticket_type_intervention", starlink_ticket_type_interventionAPIView)
router.register("starlink_ticket_but_intervention", starlink_ticket_but_interventionAPIView)
router.register("starlink_ticket_contrainte_intervention", starlink_ticket_contrainte_interventionAPIView)
router.register("starlink_ticket_type_demande_package", starlink_ticket_type_demande_packageAPIView)

# Ajout du ViewSet pour l'usage Starlink (apparaîtra dans la documentation)
router.register("starlink_usage", StarlinkUsageViewSet, basename="starlink_usage")
router.register("starlink_support_appel_canal", starlink_support_appel_canalAPIView, basename="starlink_support_appel_canal")
router.register("starlink_support_client_request", starlink_support_client_requestAPIView, basename="starlink_support_client_request")
router.register("starlink_support_sujet_demande", starlink_support_sujet_demandeAPIView, basename="starlink_support_sujet_demandeAPIView")
router.register("starlink_support_client_request_detail", starlink_support_client_request_detailAPIView, basename="starlink_support_client_request_detailAPIView")
router.register("starlink_action", StarlinkActionAPIView)
router.register("starlink_canaux", StarlinkCanauxAPIView)
router.register("starlink_messagerie", StarlinkMessagerieViewSet)
router.register("starlink_messagerie_cibles", StarlinkMessagerieCiblesViewSet)
router.register("starlink_proforma_client", StarlinkProformaClientViewSet)
router.register("starlink_proforma_kit", StarlinkProformaKitViewSet)
router.register("starlink_proforma_abonnement", StarlinkProformaAbonnementViewSet)
router.register("starlink_proforma_accessoire", StarlinkProformaAccessoireViewSet)
router.register("starlink_autre_frais", StarlinkAutreFraisAPIView)
router.register("starlink_extension_materiels", StarlinkExtensionMaterielsAPIView)
router.register("starlink_proforma_autre_frais", StarlinkProformaAutreFraisAPIView)
router.register("starlink_proforma_extension", StarlinkProformaExtensionAPIView)

router.register("historique_consommation", historique_consommationAPIView)
router.register("starlink_installation_validation", starlink_installation_validationAPIView)
router.register("starlink_installation_json", starlink_installation_jsonAPIView)
router.register("starlink_gestionnaires", StarlinkGestionnairesAPIView)
router.register("starlink_installation_equipement", StarlinkInstallationEquipementAPIView)
router.register("starlink_installation_niveau_signal", StarlinkInstallationNiveauSignalAPIView)
router.register("starlink_installation", starlink_installationAPIView)
router.register("starlink_declaration_type", StarlinkDeclarationTypeAPIView)
router.register("starlink_declaration_categorie", StarlinkDeclarationCategorieAPIView)
router.register("starlink_declaration_statut", StarlinkDeclarationStatutAPIView)
router.register("starlink_declaration", StarlinkDeclarationAPIView)
router.register("starlink_declaration_reponse", StarlinkDeclarationReponseAPIView)
router.register("starlink_declaration_service", StarlinkDeclarationServiceAPIView)
router.register("starlink_declaration_images", StarlinkDeclarationImagesAPIView)
router.register("starlink_declaration_sites", StarlinkDeclarationSitesAPIView)
router.register("starlink_declaration_historique", StarlinkDeclarationHistoriqueAPIView)
router.register("starlink_installation_image_kit", starlink_installation_image_kitAPIView)
router.register("starlink_installation_technicien", starlink_installation_technicienAPIView)
router.register("starlink_installation_validation_kit", starlink_installation_validation_kitAPIView)
router.register("starlink_programme_mission_terrain", StarlinkProgrammeMissionTerrainAPIView)
router.register("starlink_survey_utilisation_prevue", starlink_survey_utilisation_prevueAPIView)
router.register("starlink_installation_secteur_activite",StarlinkInstallationSecteurActiviteAPIView)
router.register("starlink_ancien_client_spidernet_frauduleux", StarlinkAncienClientSpidernetFrauduleuxAPIView, basename="starlink_ancien_client_spidernet_frauduleux")
router.register("starlink_audit_log", AuditLogViewSet, basename="starlink_audit_log")
router.register("starlink_faq_type_question", StarlinkFaqTypeQuestionAPIView, basename="starlink_faq_type_question")
router.register("starlink_faq_infos", StarlinkFaqInfosAPIView, basename="starlink_faq_infos")
router.register("starlink_type_recouvrement", StarlinkTypeRecouvrementAPIView, basename="starlink_type_recouvrement")
router.register("starlink_recouvrement", StarlinkRecouvrementAPIView, basename="starlink_recouvrement")

router.register("starlink_contact_sens", StarlinkContactSensAPIView, basename="starlink_contact_sens")


urlpatterns = [
    
    #======================OCTOBRE FIRST================================================
    path('oktober-fest/images/upload/', UploadImagesView.as_view(), name='upload-images'),
    path('oktober-fest/images/', ListImagesView.as_view(), name='list-images'),
    #========================OCTOBER FIST==============================================
    
    path('all-document-starlink-client/',all_document_starlink_client, name='all_document_starlink_client'),
    path('clients/trombinoscope/', StarlinkClientRechercheView.as_view(), name='starlink-client-trombinoscope'),    # path('', include(router.urls)),
    path('send_email_clients/', SendEmailView.as_view(), name='send_email'),
    path('api-index/', APIIndexView.as_view(), name='starlink-api-index'),
    path("dashboard/starlink-stats/", StarlinkDashboardStatAPIView.as_view()),
    path("dashboard/no_payer/", NonPayesListAPIView.as_view()),
    # path('usage/', StarlinkUsageAPIView.as_view(), name='starlink-usage'),
    path('usage-safe/', SafeStarlinkUsageView.as_view(), name='starlink-usage-safe'),
    # path('test-auth/', TestStarlinkAuthView.as_view(), name='starlink-test-auth'),  # Vue manquante
    path('health/', StarlinkHealthCheckView.as_view(), name='starlink-health'),
    path('debug/', SimpleDebugView.as_view(), name='starlink-debug'),
    path('minimal/', minimal_debug_view, name='starlink-minimal'),
    path('create_users_from_clients/', create_users_from_clients, name='create_users_from_clients'),
    path('test/', ultra_minimal_view, name='starlink-test'),
    path('cron_fonction_recouvrement/', cron_fonction_recouvrement, name='cron_fonction_recouvrement'),
    path('get_starlink_recouvrement_historique/', get_starlink_recouvrement_historique, name='get_starlink_recouvrement_historique'),
    path('cron_job_notification_client/', cron_job_notification_client, name='cron_job_notification_client'),
    path('send_payment_reminder_to_client/', send_payment_reminder_to_client, name='send_payment_reminder_to_client'),
    path('cron_job_notification_client_auto/', cron_job_notification_client_auto, name='cron_job_notification_client_auto'),
    path('get_client_articles_and_recharges/', get_client_articles_and_recharges, name='get_client_articles_and_recharges'),
    path('preview_def/', preview_def, name='preview_def'),
    path('starlink_survey_json_insert/', starlink_survey_json_insert, name='starlink_survey_json_insert'),
    path('starlink_dash_client_kit/', StarlinkDashClientKitAPIView.as_view(), name='dash-client-kit'),
    path('starlink_notification_client_proforma/', StarinkNotificationClientProformaView.as_view(), name='notification-client-proforma'),
    path('starlink_notification_client_proforma/list/', StarinkNotificationClientProformaListView.as_view(), name='notification-client-proforma-list'),
    path('abonnements-stats/', StarlinkAbonnementsStatAPIView.as_view(), name='starlink-abonnements-stats'),
    path('client-details/<int:client_id>/', StarlinkClientDetailsAPIView.as_view(), name='client-details-with-id'),
    path('client-details/', StarlinkClientDetailsAPIView.as_view(), name='client-details'),

    path('starlink_installation_json_insert/', starlink_installation_json_insert, name='starlink_installation_json_insert'),
    path('starlink_maintenance_json_insert/', starlink_maintenance_json_insert, name='starlink_maintenance_json_insert'),

    path(
        'api/starlink-installation/proches/',  
        starlink_installationAPIView.as_view({'get': 'proches'}),  # <--- On lie le GET à ton action custom "proches"
        name='starlink-installation-proches'
    ),
    path(
        'api/starlink-installation/proches-no-filtre/',  
        starlink_installationAPIView.as_view({'get': 'proches_no_filtre'}),  # <--- On lie le GET à ton action custom "proches"
        name='starlink-installation-proches-no-filtre'
    ),

    path(
        'api/sites_spidernet/proches/',  
        sites_spidernetAPIView.as_view({'get': 'proches'}),  # <--- On lie le GET à ton action custom "proches"
        name='sites_spidernet-proches'
    ),
    #=================================================================
    path("get_historique_consommation_auto_sl/",get_historique_consommation_auto_sl, name="get_historique_consommation_auto_sl"),
    path("traitement_starlink_survey_auto/",traitement_starlink_survey_auto, name="traitement_starlink_survey_auto"),
    path("traitement_starlink_installation_auto/",traitement_starlink_installation_auto, name="traitement_starlink_installation_auto"),
    path("starlink_notification_abonnement_cron/",starlink_notification_abonnement_cron, name="starlink_notification_abonnement_cron"),
    path("insert_abonnement_paiement_starlink/",insert_abonnement_paiement_starlink, name="insert_abonnement_paiement_starlink"),
    path("traiter_paiement/", traiter_paiement, name="traiter_paiement"),
    path("test_email_template/", test_email_template, name="test_email_template"),
    path("rapport_declarations_cloturees/", rapport_declarations_cloturees_par_jour_agent, name="rapport_declarations_cloturees"),
    path("factures_paiement_partiel/", FacturesPaiementPartielAPIView.as_view(), name="factures_paiement_partiel"),

    #==========================================================================================

    #STARLINK ========================
    path("account/", account_info_view),
    path("usage-old/", data_usage_view),
    path("usage/", data_usage_view_get_new),
    path("products/", products_view),
    path("addresses/", addresses_view),
    path("contacts/", contacts_view),
    path("managed-customers/", managed_customers_view),
    path("routers/", routers_view),
    path("routers/config/<str:config_id>/", router_config_view),
    path("service-lines/", service_lines_view),
    path("insert_service_line_to_client_kit_abonnement/", insert_service_line_to_client_kit_abonnement),
    path("service-lines/<str:sl_number>/", service_line_detail_view),
    path("user-terminals/", user_terminals_view),
    path("insert-user-telemetry-in-tb-equipement/", insert_telemetry_in_tb_equipement), 

    path("check_api_external_duplicates/", check_api_external_duplicates, name="check_api_external_duplicates"),
    #---------------telemetry endpoints ---------------#
    path("telemetry_metrics_view/", telemetry_metrics_view),
    path("telemetry/", telemetry_view),
    path("telemetry/stream/", telemetry_stream_view),
    path("telemetry/stream_v2/", telemetry_stream_view_v2),
    path("telemetry/collect/", telemetry_collect_view),
    #=====================================

    #=============================================================================================
    #=============================================================================================

    # ============================================================
    # 1. ENDPOINT EXISTANT (Données brutes)
    # ============================================================
    path('telemetry/stream-new/',TelemetryStreamView.as_view(), name='telemetry_stream'),

    # ============================================================
    # 2. KITS - Gestion des kits
    # ============================================================
    # Liste de tous les kits avec leurs statuts
    path('api/telemetry-stream/kits/',KitsListView.as_view(), name='kits_list'),

    # Statistiques globales des kits
    path('api/telemetry-stream/kits/stats/',KitsStatsView.as_view(), name='kits_stats'),

    # Kits en ligne
    path('api/telemetry-stream/kits/online/',OnlineKitsView.as_view(), name='kits_online'),

    # Tous les terminaux ET routeurs
    path('api/telemetry-stream/devices/all/',AllDevicesView.as_view(), name='kits_online'),

    # Kits hors ligne
    path('api/telemetry-stream/kits/offline/',OfflineKitsView.as_view(), name='kits_offline'),

    # Kits avec alertes
    path('api/telemetry-stream/kits/alerts/',KitsWithAlertsView.as_view(), name='kits_alerts'),

    # Kits avec obstruction
    path('api/telemetry-stream/kits/obstructed/',ObstructedKitsView.as_view(), name='kits_obstructed'),

    # Kits mal alignés
    path('api/telemetry-stream/kits/misaligned/',MisalignedKitsView.as_view(), name='kits_misaligned'),

    # Détails d'un kit spécifique
    path('api/telemetry-stream/kits/<str:device_id>/',KitDetailView.as_view(), name='kit_detail'),
    path('api/telemetry-stream/kits-detail/',KitDetailView1.as_view(), name='kit_detail_info'),

    # ✅ Nouvel endpoint utilisant /query (recommandé)
    path('telemetry/stream_v2_001/', telemetry_stream_view_v2_001, name='telemetry_stream_v2_001'),

    # Fallback avec /stream
    path('telemetry/stream_v2_fallback/', telemetry_stream_view_v2_with_fallback, name='telemetry_stream_v2_fallback'),

    # path('api/telemetry-stream/cache/health/', CacheHealthView.as_view(), name='cache_health'),
    # ============================================================
    # 3. CLIENTS - Gestion des clients connectés
    # ============================================================
    # Statistiques globales des clients
    path('api/telemetry-stream/clients/',ClientsStatsView.as_view(), name='clients_stats'),

    # Clients par kit
    path('api/telemetry-stream/clients/per-kit/',ClientsPerKitView.as_view(), name='clients_per_kit'),

    # Clients par kit (format simplifié)
    path('api/telemetry-stream/clients/summary/',ClientsSummaryView.as_view(), name='clients_summary'),

    # ============================================================
    # 4. PERFORMANCE - Métriques de performance
    # ============================================================
    # Performance globale
    path('api/telemetry-stream/performance/',PerformanceView.as_view(), name='performance'),

    # Classement des kits (top/bottom)
    path('api/telemetry-stream/performance/ranking/',PerformanceRankingView.as_view(), name='performance_ranking'),

    # ============================================================
    # 5. OBSTRUCTION - Gestion de l'obstruction
    # ============================================================
    # Statistiques d'obstruction
    path('api/telemetry-stream/obstruction/stats/',ObstructionStatsView.as_view(), name='obstruction_stats'),

    # Kits avec obstruction (paramètre threshold)
    path('api/telemetry-stream/obstruction/kits/',ObstructedKitsView.as_view(), name='obstruction_kits'),

    # ============================================================
    # 6. ALIGNEMENT - Gestion de l'alignement
    # ============================================================
    # Statistiques d'alignement
    path('api/telemetry-stream/alignment/stats/',AlignmentStatsView.as_view(), name='alignment_stats'),

    # Kits mal alignés
    path('api/telemetry-stream/alignment/misaligned/',MisalignedKitsView.as_view(), name='alignment_misaligned'),

    # ============================================================
    # 7. ALERTES - Gestion des alertes
    # ============================================================
    # Toutes les alertes
    path('api/telemetry-stream/alerts/',AlertsView.as_view(), name='alerts_list'),

    # Statistiques des alertes
    path('api/telemetry-stream/alerts/stats/',AlertsStatsView.as_view(), name='alerts_stats'),

    # ============================================================
    # 8. RAPPORTS - Génération de rapports
    # ============================================================
    # Rapport complet
    path('api/telemetry-stream/reports/full/',FullReportView.as_view(), name='report_full'),

    # Rapport journalier
    path('api/telemetry-stream/reports/daily/',DailyReportView.as_view(), name='report_daily'),

    # Rapport hebdomadaire
    path('api/telemetry-stream/reports/weekly/',WeeklyReportView.as_view(), name='report_weekly'),

    # Export CSV
    path('api/telemetry-stream/reports/export/',ExportDataView.as_view(), name='report_export'),

    # ============================================================
    # 9. DASHBOARD - Tableau de bord
    # ============================================================
    # Dashboard complet
    path('api/telemetry-stream/dashboard/',DashboardView.as_view(), name='dashboard'),

    # Dashboard simplifié (pour mobile)
    path('api/telemetry-stream/dashboard/summary/',DashboardSummaryView.as_view(), name='dashboard_summary'),

    # ============================================================
    # 10. RECOMMANDATIONS - Suggestions d'actions
    # ============================================================
    # Recommandations automatiques
    path('api/telemetry-stream/recommendations/',RecommendationsView.as_view(), name='recommendations'),

    #=============================================================================================
    #=============================================================================================
    #=============================================================================================

    # Dashboard Starlink
    path('dashboard/', include('starlink_app.modules.dashboard_starlink.urls')),
]

