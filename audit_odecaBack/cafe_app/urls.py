from rest_framework_simplejwt.views import TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView ,SpectacularRedocView

from cafe_app.modules.cafe_site_proprio.views import cafe_site_proprioAPIView
from cafe_app.modules.cafe_region.views import cafe_regionAPIView
from cafe_app.modules.cafe_site_achat.views import cafe_site_achatAPIView
from cafe_app.modules.cafe_site.views import cafe_siteAPIView
from cafe_app.modules.cafe_site_type.views import cafe_site_typeAPIView
from cafe_app.modules.cafe_champs.views import cafe_champsAPIView
from cafe_app.modules.cafe_cafeiculteur.views import *
from cafe_app.api import (
    TauxNormalCTView,
    TauxAnormalSDLView,
    TauxAnormal10PourcentView
)

from django.urls import path, include
from adrf import routers


router=routers.DefaultRouter()

router.register("cafe_site_type",cafe_site_typeAPIView)
router.register("cafe_cafeiculteur",cafe_cafeiculteurAPIView)
router.register("cafe_champs",cafe_champsAPIView)
router.register("cafe_site",cafe_siteAPIView)
router.register("cafe_site_achat",cafe_site_achatAPIView)
router.register("cafe_region",cafe_regionAPIView)
router.register("cafe_site_proprio",cafe_site_proprioAPIView)



urlpatterns = [
    path('', include(router.urls)),
    # path('cafe_site_achat_distinct_site_id/', cafe_site_achat_distinct_site_id, name="cafe_site_achat_distinct_site_id"),
    # path('cafe_achats_duplicates_with_birth_date/', CafeiculteurDuplicatesWithBirthDateView.as_view(), name="cafe_achats_duplicates_with_birth_date"),
    path('anomalie/taux_normal_ct/', TauxNormalCTView.as_view(), name="taux_normal_ct"),
    path('anomalie/taux_anormal_sdl/', TauxAnormalSDLView.as_view(), name="taux_anormal_sdl"),
    path('anomalie/taux_anomalie_10pourcent/', TauxAnormal10PourcentView.as_view(), name="taux_anomalie_10pourcent"),

]