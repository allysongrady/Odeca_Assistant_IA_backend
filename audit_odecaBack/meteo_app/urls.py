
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
from meteo_app.modules.meteo_geodata.views import MeteoGeoDataAPIView

router=routers.DefaultRouter()
router.register("meteo_hangar", MeteoHangarAPIView)
router.register("meteo_ecoles", MeteoEcolesAPIView)
router.register("meteo_weather_station", MeteoWeatherStationMeteoAPIView)
router.register("meteo_weather_observation", MeteoWeatherStationObservationAPIView)
router.register("meteo_incident", MeteoIncidentAPIView)
router.register("meteo_alert_interne", MeteoAlertInterneAPIView)
router.register("meteo_quality_daily", MeteoQualityDailyAPIView)
router.register("meteo_station", MeteoStationAPIView)
router.register("meteo_statut", MeteoStatutAPIView)
router.register("meteo_geodata", MeteoGeoDataAPIView)

urlpatterns = [
    path('', include(router.urls)),
]