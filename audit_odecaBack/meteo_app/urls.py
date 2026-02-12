
from django.urls import path, include
from adrf import routers

from meteo_app.modules.meteo_weather_observationmeteo.views import MeteoWeatherStationObservationAPIView
from meteo_app.modules.meteo_weather_stationmeteo.views import MeteoWeatherStationMeteoAPIView
from meteo_app.modules.meteo_ecoles.views import MeteoEcolesAPIView
from meteo_app.modules.meteo_hangar.views import MeteoHangarAPIView
from meteo_app.modules.meteo_incident.views import MeteoIncidentAPIView

router=routers.DefaultRouter()
router.register("meteo_hangar", MeteoHangarAPIView)
router.register("meteo_ecoles", MeteoEcolesAPIView)
router.register("meteo_weather_station", MeteoWeatherStationMeteoAPIView)
router.register("meteo_weather_observation", MeteoWeatherStationObservationAPIView)
router.register("meteo_incident", MeteoIncidentAPIView)

urlpatterns = [
    path('', include(router.urls)),
]