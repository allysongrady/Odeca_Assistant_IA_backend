from meteo_app.modules.meteo_notif_diffusion.views import send_meteo_sms_to_diffusion_list
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from adrf import routers

from meteo_app.modules.meteo_confirmation_visite_terrain.views import MeteoFieldRequestAPIView
from meteo_app.modules.meteo_diffusion_alert_history.views import MeteoDiffusionAlertHistoryAPIView
from meteo_app.modules.meteo_notif_acteur_decision.views import MeteoNotifActeurDecisionAPIView
from meteo_app.modules.meteo_communautaire_roles.views import MeteoCommunautaireRoleAPIView
from meteo_app.modules.type_rapport.views import MeteoReportTypeAPIView
from meteo_app.modules.meteo_diffusion_acteurs.views import MeteoDiffusionActeursAPIView
from meteo_app.modules.meteo_alert_decisions.views import MeteoAlertDecisionAPIView
from meteo_app.modules.meteo_acteur.views import MeteoActeurAPIView
from meteo_app.modules.meteo_diffusion_alert.views import MeteoDiffusionAlertAPIView
from meteo_app.modules.meteo_diffusion_canal.views import MeteoDiffusionCanalAPIView
from meteo_app.modules.meteo_type_acteur.views import MeteoTypeActeurAPIView
from meteo_app.modules.meteo_infra_category.views import MeteoInfraCategorieAPIView
from meteo_app.modules.meteo_infrastructure.views import MeteoInfrastructureAPIView
from meteo_app.modules.meteo_infrastructure_type.views import MeteoInfrastructureTypeAPIView
from meteo_app.modules.meteo_alert.views import MeteoAlertAPIView
from meteo_app.modules.priority_needs.views import MeteoPriorityNeedsAPIView
from meteo_app.modules.status_action.views import MeteoStatusActionAPIView
from meteo_app.modules.type_source.views import MeteoIndicatorTypeSourceAPIView
from meteo_app.modules.indicateur.views import MeteoIndicatorAPIView
from meteo_app.modules.alerte_precoce_ia import views as alerte_precoce_ai_views
from meteo_app.modules.meteo_weather_observationmeteo.views import MeteoWeatherStationObservationAPIView
from meteo_app.modules.meteo_weather_stationmeteo.views import MeteoWeatherStationMeteoAPIView

from meteo_app.modules.meteo_ecoles.views import MeteoEcolesAPIView
from meteo_app.modules.meteo_hangar.views import MeteoHangarAPIView
from meteo_app.modules.meteo_incident.views import MeteoIncidentAPIView
from meteo_app.modules.meteo_alert_interne.views import MeteoAlertInterneAPIView
from meteo_app.modules.meteo_quality_daily.views import MeteoQualityDailyAPIView
from meteo_app.modules.meteo_station.views import MeteoStationAPIView
from meteo_app.modules.meteo_statut.views import MeteoStatutAPIView
from meteo_app.modules.ews_rule.views import EwsRuleViewSet
from meteo_app.modules.meteo_geodata.views import MeteoGeoDataAPIView
from meteo_app.modules.meteo_hopital_cds.views import MeteoHopitalCdsAPIView
from meteo_app.modules.meteo_marches.views import MeteoMarchesAPIView
from meteo_app.modules.meteo_routes.views import MeteoRoutesAPIView
from meteo_app.modules.meteo_ponts.views import MeteoPontsAPIView
from meteo_app.modules.meteo_universite.views import MeteoUniversiteAPIView
from meteo_app.modules.meteo_electricite.views import MeteoElectriciteAPIView
from meteo_app.modules.meteo_district.views import MeteoDistrictAPIView
from meteo_app.modules.ews_alert.views import EwsAlertViewSet
from meteo_app.modules.ews_odk.views import kobo_observation_ingest
from meteo_app.modules.ews_odk.views import kobo_observation_meteo
from meteo_app.modules.meteo_indicator_measure.views import MeteoIndicatorMeasureAPIView
from meteo_app.modules.meteo_indicator_measure.rule_views import MeteoRuleResultAPIView
from meteo_app.modules.meteo_alert_history.views import MeteoAlertHistoryAPIView
from meteo_app.modules.meteo_rule.views import MeteoRuleAPIView
from meteo_app.modules.ews_odk_confirmation_terrain.views import kobo_confirmation_terrain
from meteo_app.modules.ews_odk_confirmation_terrain_traite.views import OdkConfirmationTerrainTraiteViewSet
from meteo_app.modules.remonte_pilier.views import RemontePilierAPIView
from meteo_app.modules.reponse_besoin.views import ReponseBesoinAPIView
from meteo_app.modules.infra_infrastructure.views import *
from meteo_app.modules.act_actor.views import *
# from meteo_app.modules.meteo


router=routers.DefaultRouter()
router.register("meteo_hangar", MeteoHangarAPIView)
router.register("meteo_ecoles", MeteoEcolesAPIView)
router.register("meteo_weather_observation", MeteoWeatherStationObservationAPIView)
router.register("meteo_incident", MeteoIncidentAPIView)
router.register("meteo_weather_station", MeteoWeatherStationMeteoAPIView)
router.register("meteo_alert_interne", MeteoAlertInterneAPIView)
router.register("meteo_quality_daily", MeteoQualityDailyAPIView)
router.register("meteo_station", MeteoStationAPIView)
router.register("meteo_statut", MeteoStatutAPIView)
# router.register("meteo_statut_alert", MeteoStatutAlertAPIView)
router.register("meteo_rule", MeteoRuleAPIView)
router.register("ews_rule", EwsRuleViewSet)
router.register("meteo_geodata", MeteoGeoDataAPIView)
router.register("meteo_hopital_cds", MeteoHopitalCdsAPIView)
router.register("meteo_marches", MeteoMarchesAPIView)
router.register("meteo_routes", MeteoRoutesAPIView)
router.register("meteo_ponts", MeteoPontsAPIView)
router.register("meteo_universite", MeteoUniversiteAPIView)
router.register("meteo_electricite", MeteoElectriciteAPIView)
router.register("meteo_district", MeteoDistrictAPIView)
router.register('ews_alerts', EwsAlertViewSet)
router.register("meteo_indicator_measure", MeteoIndicatorMeasureAPIView)
router.register(
    "odk_confirmation_terrain_traite",
    OdkConfirmationTerrainTraiteViewSet,
    basename="odk_confirmation_terrain_traite"
)
router.register("meteo_infra_categorie", MeteoInfraCategorieAPIView)
router.register("meteo_infrastructure", MeteoInfrastructureAPIView)
router.register("meteo_infra_type", MeteoInfrastructureTypeAPIView)
router.register("meteo_acteur", MeteoActeurAPIView)


router.register("meteo_alert_history", MeteoAlertHistoryAPIView)
router.register("meteo_rule_result", MeteoRuleResultAPIView)
router.register(r'assessments', alerte_precoce_ai_views.RiskAssessmentViewSet, basename='risk-assessment')
router.register(r'alerts', alerte_precoce_ai_views.AlertDecisionViewSet, basename='alert-decision')
router.register(r'diffusions', alerte_precoce_ai_views.AlertDiffusionViewSet, basename='alert-diffusion')
router.register(r'feedback', alerte_precoce_ai_views.FeedbackEventViewSet, basename='feedback-event')
router.register(r'recipients', alerte_precoce_ai_views.AlertRecipientViewSet, basename='alert-recipient')
router.register(r'meteo/indicator-type-sources', MeteoIndicatorTypeSourceAPIView, basename='meteo-indicator-type-sources')
router.register(r'meteo/status-actions', MeteoStatusActionAPIView, basename='meteo-status-actions')
router.register(r'meteo/indicators', MeteoIndicatorAPIView, basename='meteo-indicators')
router.register(r'meteo-priority-needs', MeteoPriorityNeedsAPIView, basename='meteo-priority-needs')
router.register(r'meteo/alerts', MeteoAlertAPIView, basename='meteo-alerts')
router.register(r"meteo-rules", MeteoRuleAPIView, basename="meteo-rules")
router.register(r"meteo_type_acteur", MeteoTypeActeurAPIView, basename="meteo_type_acteur")
router.register(r"meteo-alert-decisions", MeteoAlertDecisionAPIView, basename="meteo-alert-decisions")
router.register(r"meteo-report-types", MeteoReportTypeAPIView, basename="meteo-report-types")
router.register(r"notif-acteur-decisions", MeteoNotifActeurDecisionAPIView, basename="notif-acteur-decisions")


router.register("meteo_diffusion_canal", MeteoDiffusionCanalAPIView)
router.register("meteo_diffusion_alert", MeteoDiffusionAlertAPIView)
router.register("meteo_diffusion_acteurs", MeteoDiffusionActeursAPIView)
router.register("meteo_communautaire_roles", MeteoCommunautaireRoleAPIView)
router.register("meteo_diffusion_alert_history", MeteoDiffusionAlertHistoryAPIView)
router.register(r"remonte-pilier", RemontePilierAPIView, basename="remonte-pilier")
router.register(r"reponse-besoin", ReponseBesoinAPIView, basename="reponse-besoin")
router.register(r"meteo_confir_visite_terrain_actor", MeteoFieldRequestAPIView, basename="meteo_confir_visite_terrain_actor")

    

urlpatterns = [
    # Kobo webhook
    path("kobo/observation/", kobo_observation_ingest, name="kobo_observation_ingest"),
    path("kobo/observation-meteo/", kobo_observation_meteo, name="kobo_observation_meteo"),
    path("kobo/confirmation-terrain/", kobo_confirmation_terrain, name="kobo_confirmation_terrain"),  # ← nom corrigé (était en doublon)

    # Router DRF (tous tes ViewSets + action process_raw_kobo incluse)
    # path('', include(router.urls)),

    # API info
    path('health/', alerte_precoce_ai_views.health_check, name='health-check'),
    path('', alerte_precoce_ai_views.api_info, name='api-info'),

    # Surveillance endpoints
    path('surveillance/start/', alerte_precoce_ai_views.start_surveillance, name='start-surveillance'),
    path('surveillance/stop/', alerte_precoce_ai_views.stop_surveillance, name='stop-surveillance'),
    path('surveillance/status/', alerte_precoce_ai_views.surveillance_status, name='surveillance-status'),

    # Analysis endpoints
    path('analyze/', alerte_precoce_ai_views.analyze_now, name='analyze-now'),
    path('fetch-mediabox/', alerte_precoce_ai_views.fetch_mediabox, name='fetch-mediabox'),
    path('recent-alerts/', alerte_precoce_ai_views.recent_alerts, name='recent-alerts'),
    path('dashboard/', alerte_precoce_ai_views.dashboard_summary, name='dashboard-summary'),

    # Sending endpoints
    path('send/', alerte_precoce_ai_views.send_pending_alerts, name='send-alerts'),
    path('sending/status/', alerte_precoce_ai_views.sending_status, name='sending-status'),
    path('send/<int:diffusion_id>/', alerte_precoce_ai_views.send_single_diffusion, name='send-single'),

    # Logs endpoint
    path('logs/', alerte_precoce_ai_views.system_logs, name='system-logs'),
    path("send-sms-diffusion/", send_meteo_sms_to_diffusion_list, name="send-sms-diffusion"),
    
    path('api/infrastructures/proches/', InfrastructureProcheAPIView.as_view(), name='infra-proches'),
    path(
        'api/act_actor/proches/', 
        act_actorAPIView.as_view({'get': 'proches'}),  # <--- On lie le GET à ton action custom "proches"
        name='act-actor-proches'
    ),


]

# ──────────────────────────────────────────────────────────────────────────────
# Servir les fichiers média en développement (DEBUG=True)
# En production : laisser Nginx/Apache servir MEDIA_ROOT directement
# ──────────────────────────────────────────────────────────────────────────────
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)