
from django.urls import path, include
from adrf import routers

from meteo_app.modules.meteo_hangar.views import MeteoHangarAPIView

router=routers.DefaultRouter()
router.register("meteo_hangar", MeteoHangarAPIView)

urlpatterns = [
    path('', include(router.urls)),
]