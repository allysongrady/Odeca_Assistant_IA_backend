from django.urls import path
from localisation_app.modules.syst_region.views import syst_regionAPIView
from localisation_app.modules.syst_prefecture.views import syst_prefectureAPIView
from localisation_app.modules.syst_sous_prefecture.views import syst_sous_prefectureAPIView
from localisation_app.modules.syst_district.views import syst_districtAPIView
from localisation_app.modules.syst_localite.views import syst_localiteAPIView
from localisation_app.modules.syst_direction.views import SystDirectionViewSet
from localisation_app.modules.syst_fonction.views import SystFonctionViewSet
from localisation_app.modules.syst_direction_service.views import SystDirectionServiceAPIView
from rest_framework import routers

router=routers.DefaultRouter()
router.register("syst_region",syst_regionAPIView)
router.register("syst_prefecture",syst_prefectureAPIView)
router.register("syst_sous_prefecture",syst_sous_prefectureAPIView)
router.register("syst_district",syst_districtAPIView)
router.register("syst_direction",SystDirectionViewSet)
router.register("syst_direction_service",SystDirectionServiceAPIView)
router.register("syst_localite",syst_localiteAPIView)
router.register("syst_fonction",SystFonctionViewSet)


urlpatterns = [
    # path('get_stat_odeca_conakry_producteurs_region/', get_stat_odeca_conakry_producteurs_region, name='get_stat_odeca_conakry_producteurs_region'),
    # path('commune_exclude_polygons', exclude_polygons, name='exclude_polygons'),
    # path('get_region_communes_with_region/', get_region_communes_with_communes, name='get_region_communes_with_communes'),
]