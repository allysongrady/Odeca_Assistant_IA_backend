from django.urls import path
from localisation_app.modules.syst_fonction.views import SystFonctionViewSet
from localisation_app.modules.syst_pays.views import syst_paysAPIView
from adrf import routers

from localisation_app.modules.syst_societe_config_monnaie.views import syst_societe_config_monnaieAPIView

router=routers.DefaultRouter()
router.register("syst_fonction",SystFonctionViewSet,basename="syst_fonction")
router.register("syst_pays",syst_paysAPIView,basename="syst_pays")
router.register("syst_societe_config_monnaie",syst_societe_config_monnaieAPIView,basename="syst_societe_config_monnaieAPIView")


urlpatterns = [
    # path('get_region_communes_with_region/', get_region_communes_with_communes, name='get_region_communes_with_communes'),
]