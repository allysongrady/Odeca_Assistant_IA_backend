
from django.urls import path, include
from adrf import routers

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
from meteo_app.modules.ews_odk_observation.views import kobo_observation_ingest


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
router.register("meteo_rule", EwsRuleViewSet)
router.register("meteo_geodata", MeteoGeoDataAPIView)
router.register("meteo_hopital_cds", MeteoHopitalCdsAPIView)
router.register("meteo_marches", MeteoMarchesAPIView)
router.register("meteo_routes", MeteoRoutesAPIView)
router.register("meteo_ponts", MeteoPontsAPIView)
router.register("meteo_universite", MeteoUniversiteAPIView)
router.register("meteo_electricite", MeteoElectriciteAPIView)
router.register("meteo_district", MeteoDistrictAPIView)
router.register('ews_alerts', EwsAlertViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path("kobo/observation/", kobo_observation_ingest, name="kobo_observation_ingest"),
]
