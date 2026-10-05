from django.urls import path
from localisation_app.modules.syst_pays.views import syst_paysAPIView
from localisation_app.modules.collines.views import collinesAPIView,collines_oldAPIView
from localisation_app.modules.communes.views import communesAPIView,communes_oldAPIView,exclude_polygons
from localisation_app.modules.provinces.views import provincesAPIView,provinces_oldAPIView
from localisation_app.modules.zones.views import zonesAPIView,zones_oldAPIView
from localisation_app.modules.syst_sous_colline.views import syst_sous_collineAPIView
from localisation_app.modules.syst_fonction.views import SystFonctionViewSet


from rest_framework import routers

router=routers.DefaultRouter()
router.register("new/collines",collines_oldAPIView)
router.register("new/communes",communes_oldAPIView)
router.register("new-provinces",provinces_oldAPIView)
router.register("new/zones",zones_oldAPIView)

router.register("collines",collinesAPIView)
router.register("communes",communesAPIView)
router.register("provinces",provincesAPIView)
router.register("zones",zonesAPIView)
router.register("syst_sous_colline",syst_sous_collineAPIView)
router.register("syst_fonction", SystFonctionViewSet)
router.register("syst_pays", syst_paysAPIView)


urlpatterns = [
    path('commune_exclude_polygons', exclude_polygons, name='exclude_polygons'),
]