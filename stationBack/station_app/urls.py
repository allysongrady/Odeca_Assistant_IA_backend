from station_app.modules.station_station.views import *
from station_app.modules.syst_capteur.views import *
from station_app.modules.syst_produit.views import *
from station_app.modules.syst_capteur_statut.views import *
from station_app.modules.station_citerne.views import *
from station_app.modules.station_citerne_capteur.views import *
from station_app.modules.station_pompe.views import *
from station_app.modules.station_shift.views import *

from django.urls import path, re_path
from adrf import routers


router=routers.DefaultRouter()
router.register("station_station",station_stationAPIView,basename="station_station")
router.register("syst_capteur",syst_capteurAPIView,basename="syst_capteur")
router.register("syst_produit",syst_produitAPIView,basename="syst_produit")
router.register("syst_capteur_statut",syst_capteur_statutAPIView,basename="syst_capteur_statut")
router.register("station_citerne",station_citerneAPIView,basename="station_citerne")
router.register("station_citerne_capteur",station_citerne_capteurAPIView,basename="station_citerne_capteur")
router.register("station_pompe",station_pompeAPIView,basename="station_pompe")
router.register("station_shift",station_shiftAPIView,basename="station_shift")




urlpatterns = [
    
    # path('station/api/V2/schema/', SpectacularAPIView.as_view(), name='schema'),
    

    
]